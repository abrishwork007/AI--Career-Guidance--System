import matplotlib.pyplot as plt


class CareerAnalytics:
    @staticmethod
    def plot_matches(results):
        fig, ax = plt.subplots(figsize=(9, 4.5))
        ax.barh(results["Career"], results["Match Score"])
        ax.set_xlabel("Match score (%)")
        ax.set_title("Top Career Matches")
        ax.set_xlim(0, 100)
        ax.invert_yaxis()
        fig.tight_layout()
        return fig
