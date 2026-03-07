import azure.functions as func
import pyodbc

def main(req: func.HttpRequest) -> func.HttpResponse:

    try:

        employee_name = req.form.get("employee_name")
        department = req.form.get("department")
        skill_gap = req.form.get("skill_gap")
        training_area = req.form.get("training_area")
        experience_level = req.form.get("experience_level")

         # Azure SQL connection details
        server = "lms-sql-server-rt.database.windows.net"
        database = "LMSDatabase"
        db_user = "lmsadmin"
        db_password = "yourpassword"

        conn = pyodbc.connect(
          "Driver={ODBC Driver 18 for SQL Server};"
          "SERVER=tcp:lms-sql-server-rt.database.windows.net,1433;"
          "Database=LMSDatabase;"
          "Uid=lmsadmin;"
          "Pwd=Password@2026q1;"
          "Encrypt=yes;"
          "TrustServerCertificate=no;"
          "Connection Timeout=30;"
        )
        cursor = conn.cursor()

        query = """
        INSERT INTO TrainingNeeds
        (employee_name, department, skill_gap, training_area, experience_level)
        VALUES (?, ?, ?, ?, ?)
        """

        cursor.execute(query,
                       employee_name,
                       department,
                       skill_gap,
                       training_area,
                       experience_level)

        conn.commit()

        return func.HttpResponse(
            "",
            status_code=302,
            headers={"Location": "http://localhost:5500/dashboard.html"}
        )

    except Exception as e:

        return func.HttpResponse(f"Error occurred: {str(e)}")