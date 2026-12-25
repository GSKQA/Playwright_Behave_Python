import time

class ProjectsTasksPage:

    def __init__(self, page):
        self.page = page
        self.add_new_tasks = page.locator("input[value='Add New Tasks']")
        self.customer = page.locator("select[name='customerId']")
        self.project_id = page.locator("select[name='projectId']")
        self.customer_name = page.locator("[name='customerName']")
        self.project_name = page.locator("[name='projectName']")
        self.task_name = page.locator("[name='task[0].name']")
        self.create_task_button = page.locator("input[value='Create Tasks123']")

    def create_task(self, customer_item="-- new customer --",project_item="-- new project --",
                    customer_name="IND", project_name="TCS", task_name="AI"):
        time.sleep(2)  # Wait for the page to load completely
        self.add_new_tasks.click()
        if self.customer.is_visible(): self.customer.select_option(label=customer_item)
        if self.customer_name.is_visible(): self.customer_name.fill(customer_name)
        if self.project_id.is_visible(): self.project_id.select_option(label=project_item)
        if self.project_name.is_visible(): self.project_name.fill(project_name)
        self.task_name.fill(task_name)
        self.create_task_button.click()
