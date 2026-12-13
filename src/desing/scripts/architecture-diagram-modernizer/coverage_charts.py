import matplotlib.pyplot as plt


def build_pie(report):

    plt.figure()

    plt.pie(

        [

            report.resolved_connectors,

            report.total_connectors -
            report.resolved_connectors

        ],

        labels=[

            "Resolved",

            "Unresolved"

        ]
    )

    plt.savefig(
        "coverage_pie.png"
    )