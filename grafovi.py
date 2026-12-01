from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker


def parse_grafovi(filepath):
    data = {}
    current_dataset = None
    current_model = None

    with open(filepath, "r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line or line.startswith("k,"):
                continue

            parts = line.split()
            try:
                k = int(parts[0])
                prec = float(parts[1])
                sens = float(parts[2])
                spec = float(parts[3])
                data[current_dataset][current_model].append((k, prec, sens, spec))
            except ValueError:
                if line in ("Flickr", "Orkut"):
                    current_dataset = line
                    data[current_dataset] = {}
                else:
                    current_model = line
                    data[current_dataset][current_model] = []

    return data


def plot_figure1_precision_bars(data, k_target=25):
    model_order = ["tKatz(A)", "tKatz(C)", "svd(A)", "svd(C)"]
    display_labels = ["tKatz(A)", "tKatz(C)", "SVD(A)", "SVD(C)"]

    fig, axes = plt.subplots(len(data), 1, figsize=(6.0, 8.5))
    if len(data) == 1:
        axes = [axes]

    for ax, (dataset, models) in zip(axes, data.items()):
        precisions = []
        for model in model_order:
            rows = models[model]
            # Extract precision at k == k_target (e.g., k=25)
            val = next(r[1] for r in rows if r[0] == k_target)
            precisions.append(val)

        ax.bar(
            display_labels,
            precisions,
            width=0.22,
            color="#2b824d",
            edgecolor="black",
            linewidth=0.9
        )

        ax.set_ylabel("% Precision", fontsize=10)
        ax.set_title(f"{dataset} (k = {k_target})", fontsize=12, pad=10)
        ax.set_ylim(0, max(precisions) * 1.15)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.tick_params(axis="x", length=0, pad=6)
        ax.tick_params(axis="y", direction="in")

    plt.tight_layout(pad=2.0)
    plt.savefig("precision.png", dpi=300)
    plt.show()


def plot_figure2_roc_slices(data):
    model_order = ["tKatz(A)", "tKatz(C)", "svd(A)", "svd(C)"]

    styles = {
        "tKatz(A)": {"label": "tKatz(A)", "marker": "+", "markersize": 7, "color": "black", "linestyle": "-"},
        "tKatz(C)": {"label": "tKatz(C)", "marker": "o", "markersize": 6, "color": "black", "linestyle": "-", "markerfacecolor": "none"},
        "svd(A)":   {"label": "SVD(A)",   "marker": "o", "markersize": 5, "color": "black", "linestyle": "-"},
        "svd(C)":   {"label": "SVD(C)",   "marker": "x", "markersize": 6, "color": "black", "linestyle": "-"},
    }

    fig, axes = plt.subplots(len(data), 1, figsize=(6.5, 9.5))
    if len(data) == 1:
        axes = [axes]

    for ax, (dataset, models) in zip(axes, data.items()):
        for model in model_order:
            if model not in models:
                continue
            rows = models[model]
            one_minus_spec = [1.0 - r[3] for r in rows]
            avg_sens = [r[2] for r in rows]

            ax.plot(one_minus_spec, avg_sens, linewidth=1.3, **styles[model])

        formatter = ticker.ScalarFormatter(useMathText=True)
        formatter.set_scientific(True)
        formatter.set_powerlimits((-4, -3))
        ax.xaxis.set_major_formatter(formatter)

        ax.set_xlabel("1 - avg. Specificity", fontsize=10)
        ax.set_ylabel("avg. Sensitivity", fontsize=10)
        ax.set_title(f"{dataset}", fontsize=12, pad=10)
        ax.grid(True, linestyle=":", alpha=0.7)
        ax.legend(loc="upper left", frameon=True, edgecolor="black", fontsize=9)
        ax.set_xlim(left=0)
        ax.set_ylim(bottom=0)

    plt.tight_layout(pad=2.0)
    plt.savefig("roc.png", dpi=300)
    plt.show()


def plot_figure3_svd_D_comparison(data):
    model_order = ["svd(C)", "svd(C'(ATA))", "svd(C'(lam*ATA))"]

    styles = {
        "svd(C)":           {"label": "SVD(C)",             "marker": "+", "markersize": 7, "color": "black", "linestyle": "-"},
        "svd(C'(ATA))":     {"label": r"SVD(C'($D_2$))",   "marker": "o", "markersize": 6, "color": "black", "linestyle": "-", "markerfacecolor": "none"},
        "svd(C'(lam*ATA))": {"label": r"SVD(C'($D_3$))",   "marker": "o", "markersize": 4.5, "color": "black", "linestyle": "-"},
    }

    fig, axes = plt.subplots(len(data), 1, figsize=(6.5, 9.5))
    if len(data) == 1:
        axes = [axes]

    for ax, (dataset, models) in zip(axes, data.items()):
        for model in model_order:
            if model not in models:
                continue
            rows = models[model]
            one_minus_spec = [1.0 - r[3] for r in rows]
            avg_sens = [r[2] for r in rows]

            ax.plot(one_minus_spec, avg_sens, linewidth=1.3, **styles[model])

        formatter = ticker.ScalarFormatter(useMathText=True)
        formatter.set_scientific(True)
        formatter.set_powerlimits((-4, -3))
        ax.xaxis.set_major_formatter(formatter)

        ax.set_xlabel("1 - avg. Specificity", fontsize=10)
        ax.set_ylabel("avg. Sensitivity", fontsize=10)
        ax.set_title(f"odabir D — {dataset}", fontsize=12, pad=10)
        ax.grid(True, linestyle=":", alpha=0.7)
        ax.legend(loc="lower right", frameon=True, edgecolor="black", fontsize=9)
        ax.set_xlim(left=0)

    plt.tight_layout(pad=2.0)
    plt.savefig("roc_D.png", dpi=300)
    plt.show()


if __name__ == "__main__":
    script_dir = Path(__file__).resolve().parent
    file_path = script_dir / "data" / "grafovi.txt"

    parsed_data = parse_grafovi(file_path)

    plot_figure1_precision_bars(parsed_data, k_target=50)
    plot_figure2_roc_slices(parsed_data)
    plot_figure3_svd_D_comparison(parsed_data)