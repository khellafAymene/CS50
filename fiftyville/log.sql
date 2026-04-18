-- Keep a log of any SQL queries you execute as you solve the mystery.
-- Find crime scene description
SELECT description FROM crime_scene_reports
       WHERE year=2023
       AND month=7
       AND day=28
       AND street='Humphrey Street';
-- Doing interviews with people and getting transcript from each one in that day
SELECT name,transcript FROM interviews
       WHERE year=2023
       AND month=7
       AND day=28;
-- trying to find the license_plate of thief who left in the time frame using the bakery_security_logs
SELECT license_plate, activity, hour, minute
FROM bakery_security_logs
WHERE year = 2023
  AND month = 7
  AND day = 28
  AND hour = 10
  AND minute > 15
  AND minute < 25
  AND activity ='exit';
-- find the call that the thief do and which last for less than a minute when he was leaving the bakery
SELECT caller,receiver,duration FROM phone_calls
       WHERE month=7
       AND day=28
       AND duration<60;
-- find informations about the atm_transaction which the thief did
SELECT account_number,amount FROM atm_transactions
       WHERE year=2023
       AND month=7
       AND day=28
       AND transaction_type='withdraw'
       AND atm_location='Humphrey Lane';
-- find informations about the bank_accounts holders and their informations who leave the bakery using their license_plate and their phone number from the call he did and last less than 60 seconds
SELECT people.name, bank_accounts.account_number, bank_accounts.creation_year, people.phone_number,people.passport_number, people.license_plate
FROM bank_accounts
JOIN people ON people.id = bank_accounts.person_id

WHERE people.license_plate IN (
    SELECT license_plate
    FROM bakery_security_logs
    WHERE year = 2023
      AND month = 7
      AND day = 28
      AND hour = 10
      AND activity = 'exit'
)
AND people.phone_number IN (
    SELECT caller
    FROM phone_calls
    WHERE month = 7
      AND day = 28
      AND duration < 60
    UNION
    SELECT receiver
    FROM phone_calls
    WHERE month = 7
      AND day = 28
      AND duration < 60
);
-- find informations about the airport from which they departed
SELECT abbreviation,full_name,city FROM airports
       WHERE city='Fiftyville';
-- find informations about flights departed from Fiftyville Regional Airport in the month 7 day 29 year 2023 and has the same passport number as the ones who did a withdraw from the ATM
SELECT airports.full_name,flights.destination_airport_id,flights.id,flights.hour,flights.minute,passengers.passport_number,passengers.seat
FROM flights
JOIN airports ON flights.origin_airport_id=airports.id
JOIN passengers ON passengers.flight_id=flights.id
       WHERE year=2023
       AND month=7
       AND day=29
       AND (passengers.passport_number='5773159633'
            OR passengers.passport_number='3592750733'
            OR passengers.passport_number='1988161715');
-- find the name of city the thief ESCAPED TO through the airport they go to
SELECT flights.id,flights.destination_airport_id,airports.full_name,airports.city
FROM flights JOIN airports ON flights.destination_airport_id=airports.id
WHERE  month=7
       AND day=29
       AND flights.destination_airport_id=4
;
--find name of the thief
SELECT p.name,p.phone_number,p.passport_number FROM people p
       JOIN passengers ps ON p.passport_number=ps.passport_number
       JOIN bakery_security_logs bs ON p.license_plate=bs.license_plate
       WHERE ps.flight_id= 36
       AND bs.year = 2023
       AND bs.month = 7
       AND bs.day = 28
       AND bs.hour = 10
       AND bs.minute > 15
       AND bs.minute < 25
       AND p.name IN ('Bruce','Diana','Taylor');
--find number of the reciever
SELECT caller,receiver,duration FROM phone_calls
       WHERE caller='(367) 555-5533'
       AND month=7
       AND day=28
       AND duration<60;
--find name of the reciever
SELECT name FROM people
       WHERE phone_number='(375) 555-8161';
