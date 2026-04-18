-- database: c:\Users\Aymene\Desktop\project\yourkid.db
.system clear
DROP TABLE parents ;
DROP TABLE children ;

CREATE TABLE parents (
	first_name	TEXT,
	last_name	TEXT,
	phone		TEXT,
	username	TEXT,
	password	TEXT,
	PRIMARY KEY(username)
);

INSERT INTO parents (first_name, last_name, phone ,username, password) 
VALUES ('parent 1', 'parent 1', '123456789','aymene1khellaf','0123456789');

INSERT INTO parents (first_name, last_name, phone ,username, password) 
VALUES ('parent 2', 'parent 2', '123456789','aymene2khellaf','0123456789');

INSERT INTO parents (first_name, last_name, phone ,username, password) 
VALUES ('parent 3', 'parent 3', '123456789','aymene3khellaf','0123456789');

CREATE TABLE children (
	ID		TEXT,
	first_name	TEXT,
	last_name	TEXT,
	Birthday	TEXT,
	EI		TEXT,
	AcademicL	TEXT,
	username	TEXT,
	PRIMARY KEY(ID),
	FOREIGN KEY(username) REFERENCES parents(username)
);

INSERT INTO children (ID,first_name, last_name, Birthday , EI , AcademicL, username) 
VALUES ('111','child 1','child 1','01-01-2000','school 1','level 1','aymene1khellaf');

INSERT INTO children (ID,first_name, last_name, Birthday , EI , AcademicL, username) 
VALUES ('222','child 2','child 2','02-02-2000','school 2','level 2','aymene2khellaf');

INSERT INTO children (ID,first_name, last_name, Birthday , EI , AcademicL, username) 
VALUES ('333','child 3','child 3','03-03-2000','school 3','level 3','aymene3khellaf');

INSERT INTO children (ID,first_name, last_name, Birthday , EI , AcademicL, username) 
VALUES ('444','child 4','child 4','04-04-2000','school 4','level 4','aymene1khellaf');

INSERT INTO children (ID,first_name, last_name, Birthday , EI , AcademicL, username) 
VALUES ('555','child 5','child 5','05-05-2000','school 5','level 5','aymene2khellaf');


CREATE TABLE absences (
	ID_abs		TEXT,
	day		TEXT,
	time		TEXT,
	reason		TEXT,
	ID		TEXT,
	PRIMARY KEY(ID_abs),
	FOREIGN KEY(ID) REFERENCES children (ID)
);


INSERT INTO absences (ID_abs , day , time , reason , ID ) 
VALUES ('1','01-01-2025','08:00','Unjustified','111');

INSERT INTO absences (ID_abs , day , time , reason , ID ) 
VALUES ('2','02-01-2025','08:00','Unjustified','222');

INSERT INTO absences (ID_abs , day , time , reason , ID ) 
VALUES ('3','03-01-2025','08:00','Unjustified','333');

INSERT INTO absences (ID_abs , day , time , reason , ID ) 
VALUES ('4','04-01-2025','08:00','Unjustified','444');

INSERT INTO absences (ID_abs , day , time , reason , ID ) 
VALUES ('5','05-01-2025','08:00','Unjustified','555');

CREATE TABLE results (
	ID_re		TEXT,
	material_1		TEXT,
	material_2		TEXT,
	material_3		TEXT,
	ID		TEXT,
	PRIMARY KEY(ID_re),
	FOREIGN KEY(ID) REFERENCES children (ID)
);

INSERT INTO results (ID_re , material_1 , material_2 , material_3 , ID ) 
VALUES ('1','11.01','11.02','11.03','111');

INSERT INTO results (ID_re , material_1 , material_2 , material_3 , ID ) 
VALUES ('2','12.01','12.02','12.03','222');

INSERT INTO results (ID_re , material_1 , material_2 , material_3 , ID ) 
VALUES ('3','13.01','13.02','13.03','333');

INSERT INTO results (ID_re , material_1 , material_2 , material_3 , ID ) 
VALUES ('4','14.01','14.02','14.03','444');

INSERT INTO results (ID_re , material_1 , material_2 , material_3 , ID ) 
VALUES ('5','15.01','15.02','15.03','555');