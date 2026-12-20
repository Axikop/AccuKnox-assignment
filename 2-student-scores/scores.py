import requests
import pandas as pd
import matplotlib.pyplot as plt

API_URL = 'https://raw.githubusercontent.com/Axikop/AccuKnox-assignment/refs/heads/main/2-student-scores/scores.json'


def main():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()

        df = pd.DataFrame(response.json())

        avg_score = df['score'].mean()

        print("Average Test Score:", avg_score)

        plt.bar(df['student_id'], df['score'], color='skyblue')

        plt.axhline(
            y=avg_score,
            color='red',
            linestyle='--',
            label=f'Average Score: {avg_score:.2f}'
        )

        plt.title('Test Scores by Student')
        plt.xlabel('Student ID')
        plt.ylabel('Score')
        plt.legend()

        plt.tight_layout()
        plt.savefig('scores_chart.png', dpi=150)
        plt.show()

    except requests.RequestException as err:
        print("Could not fetch data from the API:", err)
        return


if __name__ == "__main__":
    main()