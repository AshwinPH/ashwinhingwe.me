
import pandas as pd

def main():
    project_table = pd.read_csv("ashwinhingwe.me-dev/projects/project_table.csv")
    project_section = ""
    with open("ashwinhingwe.me-dev/base_projects.html") as base_page:
        for project in project_table.iterrows():
            project_details = project[1]
            project_title = project_details["project_name"]
            project_description = project_details["project_description"]
            page_name = project_details["page_name"]
            project_image = project_details["project_image"]

            project_thumbnail = "<article class=\"project-item\">" \
            "\t <h2>" + project_title + "</h2>" \
            "<img\n\tclass=\"profile-pic\"\n\tsrc=" + "img/" + project_image + "alt=\"" + project_title +"/>"
            "\t <p>" + project_description + "</p>"

            print(project_thumbnail)
            project_section = project_section + "\n" + project_thumbnail

    with open("ashwinhingwe.me-dev/test_out.txt", "w") as test:
        test.write(project_section)

main()
