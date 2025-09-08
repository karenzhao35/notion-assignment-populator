import os
import json
from dotenv import load_dotenv
from notion_client import Client

load_dotenv()
notion = Client(auth=os.getenv("NOTION_TOKEN"))
database_id = os.getenv("DATABASE_ID")

def create_assignment(name, due_date, class_name, type_="Assignment"):
    """
    Creates a single page in the Notion database.
    """
    return notion.pages.create(
        parent={"database_id": database_id},
        properties={
            "Name": {"title": [{"text": {"content": name}}]},
            "Date": {"date": {"start": due_date}},
            "Class": {"select": {"name": class_name}},
            "Type": {"select": {"name": type_}},
        },
    )

def main():
    with open("courses.json", "r") as f:
        data = json.load(f)

    for course in data["courses"]:
        class_name = course["class_name"]
        type_ = course.get("type", "Assignment")
        name = course.get("name", type_)
        dates = course["dates"]

        for i, due_date in enumerate(dates, start=1):
            assignment_name = f"{name} {i}"
            create_assignment(assignment_name, due_date, class_name, type_)
            print(f"Created {assignment_name} for {class_name}, due {due_date}")

if __name__ == "__main__":
    main()
