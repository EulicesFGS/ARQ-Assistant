def export_html(
        report):

    html = f"""

<html>

<body>

<h1>

Coverage

{report.coverage_percentage}%

</h1>

</body>

</html>

"""

    with open(
            "report.html",
            "w",
            encoding="utf-8") as fp:

        fp.write(html)