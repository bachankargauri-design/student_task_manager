import mysql.connector

# Database connection details
def get_database_connection():

    connection = mysql.connector.connect(

        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "2uorLv8f67YHCiX.root",
        password = "klBqe0C2aPj15bFB",
        database = "student_task_manager",
        port = 4000
    )
    return connection