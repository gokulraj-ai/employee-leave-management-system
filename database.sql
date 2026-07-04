CREATE DATABASE leave_management;
USE leave_management;

CREATE TABLE employees (
    emp_id    INT AUTO_INCREMENT PRIMARY KEY,
    name      VARCHAR(100) NOT NULL,
    department VARCHAR(100) NOT NULL
);

CREATE TABLE leaves (
    leave_id   INT AUTO_INCREMENT PRIMARY KEY,
    emp_id     INT NOT NULL,
    start_date DATE NOT NULL,
    end_date   DATE NOT NULL,
    reason     VARCHAR(255),
    status     ENUM('Pending', 'Approved', 'Rejected') DEFAULT 'Pending',
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
);