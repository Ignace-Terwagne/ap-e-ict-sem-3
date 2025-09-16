from jinja2 import Environment, FileSystemLoader, select_autoescape

env = Environment(
    loader=FileSystemLoader("."),
    autoescape=select_autoescape()
)

template = env.get_template("template.html")
print(template.render(
    fruits = ["appel", "peer", "banaan"]
))