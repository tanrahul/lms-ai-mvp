import azure.functions as func
import pyodbc

def main(req: func.HttpRequest) -> func.HttpResponse:

    try:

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

        cursor.execute("""
        SELECT employee_name, department, skill_gap, training_area, experience_level
        FROM TrainingNeeds
        """)

        rows = cursor.fetchall()

        table_html = """
        <h2>TNA Analytics Dashboard</h2>
        <table border='1' cellpadding='10'>
        <tr>
        <th>Employee</th>
        <th>Department</th>
        <th>Skill Gap</th>
        <th>Training Area</th>
        <th>Experience Level</th>
        </tr>
        """

        for r in rows:

            table_html += f"""
            <tr>
            <td>{r.employee_name}</td>
            <td>{r.department}</td>
            <td>{r.skill_gap}</td>
            <td>{r.training_area}</td>
            <td>{r.experience_level}</td>
            </tr>
            """

        table_html += "</table>"

        return func.HttpResponse(table_html, mimetype="text/html")

    except Exception as e:

        return func.HttpResponse(f"Error: {str(e)}")