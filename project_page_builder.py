
import csv
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PROJECTS_DIRECTORY = ROOT / "projects"
PROJECT_TABLE = PROJECTS_DIRECTORY / "project_table.csv"
PROJECTS_TEMPLATE = ROOT / "base_projects.html"
PROJECTS_OUTPUT = ROOT / "projects.html"
PROJECT_CARDS_MARKER = "<!-- PROJECT_CARDS -->"


def load_projects():
        with PROJECT_TABLE.open("r", encoding="utf-8-sig", newline="") as project_file:
                projects = list(csv.DictReader(project_file))

        required_columns = {
                "project_name",
                "page_name",
                "Year",
                "project_description",
                "project_image",
        }
        if not projects:
                raise ValueError(f"No projects found in {PROJECT_TABLE}")
        missing_columns = required_columns.difference(projects[0])
        if missing_columns:
                missing = ", ".join(sorted(missing_columns))
                raise ValueError(f"Missing required CSV columns: {missing}")

        return [project for project in projects if any(value for value in project.values())]


def project_image_markup(project, image_prefix):
        image_name = (project.get("project_image") or "").strip()
        image_path = ROOT / "img" / image_name if image_name else None
        title = escape((project.get("project_name") or "Untitled project").strip(), quote=True)

        if image_path and image_path.is_file():
                source = escape(f"{image_prefix}{image_name}", quote=True)
                return f'<img class="project-thumbnail" src="{source}" alt="{title}">' 

        return '<div class="project-image-placeholder" role="img" aria-label="Project image coming soon">Image coming soon</div>'


def render_project_card(project):
        title = escape((project.get("project_name") or "Untitled project").strip())
        page_name = escape((project.get("page_name") or "").strip(), quote=True)
        description = escape((project.get("project_description") or "Project description coming soon.").strip())
        year = escape((project.get("Year") or "Year not specified").strip())
        image = project_image_markup(project, "img/")

        return f'''          <article class="project-item">
                        <a class="project-image-link" href="projects/{page_name}.html">{image}</a>
                        <div class="project-item-content">
                            <h2><a class="project-title" href="projects/{page_name}.html">{title}</a></h2>
                            <p class="project-year">{year}</p>
                            <p>{description}</p>
                        </div>
                    </article>'''


def render_project_page(project):
        title_text = (project.get("project_name") or "Untitled project").strip()
        title = escape(title_text)
        description = escape((project.get("project_description") or "Project description coming soon.").strip())
        year = escape((project.get("Year") or "Year not specified").strip())
        image = project_image_markup(project, "../img/")

        return f'''<!DOCTYPE html>
<html lang="en">
    <head>
        <meta charset="UTF-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
        <title>{title} | Ashwin Hingwe</title>
        <link rel="stylesheet" href="../style.css" />
    </head>
    <body>
        <div class="page-shell">
            <aside class="sidebar">
                <a class="brand" href="../index.html">Ashwin Hingwe</a>
                <nav aria-label="Main navigation">
                    <a href="../index.html">Home</a>
                    <a href="../experience.html">Experience</a>
                    <a href="../projects.html">Projects</a>
                    <a href="../resources.html">Resources</a>
                </nav>
            </aside>

            <main class="content">
                <a class="back-link" href="../projects.html">Back to projects</a>
                <h1>{title}</h1>
                <p class="project-year">{year}</p>

                <div class="project-overview">
                    {image}
                    <p>{description}</p>
                </div>

                <section>
                    <h2>Project Details</h2>
                    <p>More project details coming soon.</p>
                </section>

                <section>
                    <h2>Photos</h2>
                    <div class="project-placeholder">Project photos coming soon.</div>
                </section>

                <section>
                    <h2>Links and Files</h2>
                    <div class="project-placeholder">Documentation and project links coming soon.</div>
                </section>
            </main>
        </div>
    </body>
</html>
'''


def main():
        projects = load_projects()
        template = PROJECTS_TEMPLATE.read_text(encoding="utf-8")
        if PROJECT_CARDS_MARKER not in template:
                raise ValueError(f"Project cards marker not found in {PROJECTS_TEMPLATE}")

        cards = "\n\n".join(render_project_card(project) for project in projects)
        PROJECTS_OUTPUT.write_text(template.replace(PROJECT_CARDS_MARKER, cards), encoding="utf-8")

        created_pages = 0
        for project in projects:
                page_name = (project.get("page_name") or "").strip()
                if not page_name or any(character not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-" for character in page_name):
                        raise ValueError(f"Invalid or missing page_name: {page_name!r}")

                page_path = PROJECTS_DIRECTORY / f"{page_name}.html"
                if not page_path.exists():
                        page_path.write_text(render_project_page(project), encoding="utf-8")
                        created_pages += 1

        print(f"Updated {PROJECTS_OUTPUT.name}; created {created_pages} project page(s).")


if __name__ == "__main__":
        main()
