import time
from behave import given, when, then
from page_objects.login_page import LoginPage
from page_objects.projects_tasks_page import ProjectsTasksPage
from page_objects.user_page import UserPage


@given("user login to the application")
def login_to_application(context):
    context.login_page = LoginPage(context.page)
    context.login_page.login_to_application("admin", "manager")
    time.sleep(2)  # Wait for the page to load completely

@when("user creates multiple users")
def create_multiple_users(context):
    timestamp = context.timestamp
    context.user_page = UserPage(context.page)
    for row in context.table:
        username = row["user_name"]+timestamp
        password = username
        first_name = username
        last_name = username

        context.user_page.create_user(
            username,
            password,
            first_name,
            last_name
        )


@when("user creates task '{task_name}' for customer '{customer_name}' and project '{project_name}'")
def create_task(context, task_name, customer_name, project_name):

    timestamp = context.timestamp

    task_name = f"{task_name}_{timestamp}"
    customer_name = f"{customer_name}_{timestamp}"
    project_name = f"{project_name}_{timestamp}"

    print(f"Task Name: {task_name}")
    print(f"Customer Name: {customer_name}")
    print(f"Project Name: {project_name}")

    context.projects_tasks_page = ProjectsTasksPage(context.page)

    context.projects_tasks_page.create_task(
        task_name=task_name,
        customer_name=customer_name,
        project_name=project_name
    )


@then("logout_from_application")
def logout_from_application(context):
    context.login_page.logout_from_application()