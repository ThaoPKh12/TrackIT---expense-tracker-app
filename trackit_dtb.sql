DROP TABLE IF EXISTS Budget;
DROP TABLE IF EXISTS Category;
DROP TABLE IF EXISTS Account;
DROP TABLE IF EXISTS User;
DROP TABLE IF EXISTS Expense;

CREATE TABLE User (
    user_id         INTEGER PRIMARY KEY     NOT NULL,
    user_fname      VARCHAR(20)     NOT NULL,
    user_email      VARCHAR(255) UNIQUE   NOT NULL,
    user_dob        DATE,
    user_password   VARCHAR(255)    NOT NULL
);

CREATE TABLE Account (
	account_id      VARCHAR(10)	    NOT NULL,
    user_id         INTEGER         NOT NULL,
	account_name	VARCHAR(20)	    NOT NULL,
	bank_name		VARCHAR(20)	    NOT NULL,
	currency_unit	VARCHAR(5)	    NOT NULL,
CONSTRAINT Account_PK PRIMARY KEY (account_id),
CONSTRAINT Account_FK FOREIGN KEY (user_id) REFERENCES User(user_id)
);

CREATE TABLE Category (
    category_id     VARCHAR(10)     NOT NULL,
    user_id         INTEGER         NOT NULL,
    category_name   VARCHAR(20)     NOT NULL,
CONSTRAINT Category_PK PRIMARY KEY (category_id),
CONSTRAINT Category_FK FOREIGN KEY (user_id) REFERENCES User(user_id),
CONSTRAINT Category_Unique UNIQUE (user_id, category_name)
);

CREATE TABLE Budget (
    budget_id       VARCHAR(10)     NOT NULL,
    category_id     VARCHAR(10)     NOT NULL,
    user_id         INTEGER         NOT NULL,
    budget_amount   DECIMAL(10, 2)  NOT NULL,
    budget_type     VARCHAR(10)     NOT NULL,
    start_date      DATE            NOT NULL,
    end_date        DATE,
CONSTRAINT Budget_PK PRIMARY KEY (budget_id),
CONSTRAINT Budget_FK1 FOREIGN KEY (user_id) REFERENCES User(user_id),
CONSTRAINT Budget_FK2 FOREIGN KEY (category_id) REFERENCES Category(category_id)
);

CREATE TABLE Expense (
    expense_id      INTEGER PRIMARY KEY     NOT NULL,    
    account_id      VARCHAR(10)	    NOT NULL,
    category_id     VARCHAR(10)     NOT NULL,
    expense_date    DATE            NOT NULL,
    expense_amount  DECIMAL(10,2)   NOT NULL,
    expense_detail  VARCHAR(50)     NOT NULL,
CONSTRAINT Expense_FK1  FOREIGN KEY (account_id) REFERENCES Account(account_id),
CONSTRAINT Expense_FK2  FOREIGN KEY (category_id) REFERENCES Category(category_id)
);