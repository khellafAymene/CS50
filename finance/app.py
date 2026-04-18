from helpers import apology, login_required, lookup, usd
from werkzeug.security import check_password_hash, generate_password_hash
from flask_session import Session
from flask import Flask, redirect, render_template, request, session
from cs50 import SQL
import datetime
from werkzeug.security import generate_password_hash
current_date = datetime.date.today()
current_time = datetime.datetime.now().time()


# Configure application
app = Flask(__name__)

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///finance.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    user_id = session["user_id"]
    user = db.execute("SELECT username FROM users WHERE id = ?", user_id)

    if len(user) == 0:

        return apology("User not found", 404)

    username = user[0]["username"]
    stocks = db.execute("SELECT symbol, shares FROM portfolio WHERE username = ?", username)

    total_sum = []

    for stock in stocks:
        symbol = stock["symbol"]
        shares = stock["shares"]
        price = lookup(symbol)["price"]
        total = shares * price
        stock["price"] = usd(price)
        stock["total"] = usd(total)
        total_sum.append(total)

    cash_available = db.execute("SELECT cash FROM users WHERE username = ?", username)[0]["cash"]

    cash_total = cash_available + sum(total_sum)

    return render_template("index.html", stocks=stocks, cash_available=usd(cash_available), cash_total=usd(cash_total))


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    """Buy shares of stock"""

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Store the dictionary returned from the search in a variable
        look = lookup(request.form.get("symbol"))

        # Store the shares inputted
        shares = request.form.get("shares")

        # If the symbol searched or number of shares is invalid, return apology
        if look is None:
            return apology("Invalid symbol", 400)
        elif not shares.isdigit() or float(shares) < 0:
            return apology("Invalid share value", 400)

        # Store how much money the user has
        cash = db.execute("SELECT cash FROM users WHERE id = :uid", uid=int(session['user_id']))

        # Store the value of purchase
        value = look["price"] * float(shares)

        # If the user doesn't have enough money, apologize
        if int(cash[0]["cash"]) < value:
            return apology("You don't have enough money to proceed", 403)

        # If the user can afford the purchase, proceed
        else:
            # Subtract the value of purchase from the user's cash
            db.execute("UPDATE users SET cash = cash - :value WHERE id = :uid",
                       value=value, uid=int(session['user_id']))

            # Add the transaction to the user's history
            db.execute("INSERT INTO history (username, operation, symbol, price, shares, date, time) VALUES (:username, 'BUY', :symbol, :price, :shares, :date, :time)",
                       username=db.execute("SELECT username FROM users WHERE id = :uid",
                                           uid=int(session['user_id']))[0]["username"],
                       symbol=look['symbol'], price=look['price'], shares=request.form.get('shares'), date=current_date, time=current_time)

            # Add the stock to the user's portfolio
            db.execute("INSERT INTO portfolio (username, symbol, shares) VALUES (:username, :symbol, :shares)",
                       username=db.execute("SELECT username FROM users WHERE id = :uid",
                                           uid=int(session['user_id']))[0]["username"],
                       symbol=look['symbol'], shares=request.form.get('shares'))

            # Render the bought.html template with the purchase details
            return render_template("bought.html", symbol=look['symbol'], shares=request.form.get('shares'), price=look['price'], total_cost=value)

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        # Render the buy.html template for the initial form
        return render_template("buy.html")


@app.route("/history")
@login_required
def history():
    # Store the username of the logged-in user
    username = db.execute("SELECT username FROM users WHERE id = ?",
                          int(session['user_id']))[0]["username"]

    # Retrieve stock information from 'history' table for the logged-in user
    stocks = db.execute(
        "SELECT operation, symbol, price, date, time, shares FROM history WHERE username = ?", username)

    # List to store modified stock information
    modified_stocks = []

    # Iterate over the stocks list to append additional information
    for stock in stocks:
        operation = stock["operation"]
        symbol = stock["symbol"]
        shares = stock["shares"]
        price = lookup(symbol)["price"]
        total = price * shares  # Calculate the total value

        # Create a new dictionary with modified stock information
        modified_stock = {
            "operation": operation,
            "symbol": symbol,
            "price": price,
            "date": stock["date"],
            "time": stock["time"],
            "shares": shares,
            "total": total
        }

        modified_stocks.append(modified_stock)  # Add modified stock information to the list

    return render_template("history.html", stocks=modified_stocks)


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    """Get stock quote."""
    if request.method == "GET":
        return render_template("quote.html")
    else:
        symbol = request.form.get("symbol")

        if symbol is not None:
            stock_data = lookup(symbol)

            if stock_data is not None:
                return render_template("quoted.html", stock_data=stock_data)
            else:
                return apology("Error! This symbol does not exist", 400)

        else:
            return apology("Missing symbol", 400)


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    if request.method == "GET":
        return render_template("register.html")
    else:
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")
        if not request.form.get("username"):
            return apology("must provide username", 400)
        elif not password:
            return apology("must provide password with at least 5 alphabetic characters, include at least one uppercase letter, and contain numbers", 400)
        elif not confirmation:
            return apology("must confirm your password", 400)
        elif password != confirmation:
            return apology("passwords do not match", 400)

        hash = generate_password_hash(password)
        try:
            db.execute(
                "INSERT INTO users (username, hash) VALUES(:username, :hash)",
                username=request.form.get("username"),
                hash=hash
            )
            user_id = db.execute("SELECT LAST_INSERT_ROWID()")[0]["LAST_INSERT_ROWID()"]
        except:
            return apology("Username already exists")

        session["user_id"] = user_id

        return redirect("/")


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""

    # Store the username
    username = db.execute("SELECT username FROM users WHERE id = ?",
                          int(session["user_id"]))[0]["username"]

    if request.method == "POST":
        # Store the symbol inputted
        symbol = request.form.get("symbol")

        # Retrieve stock information
        stock_info = lookup(symbol)

        # Check if the symbol is valid
        if stock_info is None:
            return apology("Invalid symbol", 400)

        # Store the number of shares inputted
        shares = int(request.form.get("shares"))

        # Retrieve the number of shares the user has
        user_shares = db.execute(
            "SELECT shares FROM portfolio WHERE username = ? AND symbol = ?",
            username, symbol
        )[0]["shares"]

        # Check if the number of shares is valid
        if not shares or not str(shares).isdigit() or shares < 1 or shares > user_shares:
            return apology("Invalid share number", 400)

        # Calculate the value of the sale
        value = stock_info["price"] * shares

        # Update the user's cash
        db.execute("UPDATE users SET cash = cash + ? WHERE id = ?", value, int(session["user_id"]))

        # Insert the transaction into the history table
        current_date = datetime.date.today()
        current_time = datetime.datetime.now().time()
        db.execute(
            "INSERT INTO history (username, operation, symbol, price, shares, date, time) VALUES (?, 'SELL', ?, ?, ?, ?, ?)",
            username, symbol, stock_info["price"], shares, current_date, current_time
        )

        # If the user is selling all the shares, remove the stock from the portfolio
        if shares == user_shares:
            db.execute(
                "DELETE FROM portfolio WHERE username = ? AND symbol = ?",
                username, symbol
            )
        # If the user is selling only a portion of the shares, update the portfolio
        else:
            db.execute(
                "UPDATE portfolio SET shares = ? WHERE username = ? AND symbol = ?",
                user_shares - shares, username, symbol
            )

        # Redirect the user to the portfolio page
        return redirect("/")

    else:
        # User reached route via GET (as by clicking a link or via redirect)

        # Get the symbols from the portfolio for the select list
        symbols = db.execute(
            "SELECT symbol FROM portfolio WHERE username = ?",
            username
        )

        return render_template("sell.html", symbols=symbols)
