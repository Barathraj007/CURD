# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date:0112.26
## AIM

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM

1. Create a Django project and an application.
2. Define the `Student` model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the `home()` view to retrieve and display all student records.
6. Create the `add()` view to insert a new student record into the database.
7. Create the `update()` view to modify an existing student record using its ID.
8. Create the `delete()` view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## PROGRAM
```c

<!DOCTYPE html>
<html>
<head>
    <title>Customer Churn Rate Calculator</title>
</head>

<body>
    <center>

        <h2>Customer Churn Rate Calculator</h2>

        <form method="POST">
            {% csrf_token %}

            <label>Total Customers at Start:</label><br>
            <input type="number" name="cstart" required min="1">
            <br><br>

            <label>Customers Lost:</label><br>
            <input type="number" name="clost" required min="0">
            <br><br>

            <button type="submit">Calculate</button>
        </form>

        {% if churn is not None %}
            <h3>Customer Start: {{ cstart }}</h3>
            <h3>Customers Lost: {{ clost }}</h3>
            <h3>Customer Churn Rate: {{ churn }} %</h3>
        {% endif %}

    </center>
</body>
</html>


```



## OUTPUT

<img width="1286" height="1032" alt="image" src="https://github.com/user-attachments/assets/c5be8cfe-219e-4c23-86a2-a46ac60880bf" />


## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.


