'''
Question 8: Pandas DataFrame with Computed Column
Create DataFrame and add computed columns
'''

import pandas as pd

def create_dataframe_with_computed_column():
    '''
    Create DataFrame and add computed columns
    '''
    # Create original data
    data = {
        "A": [1, 2, 2, 1],
        "B": [3.1, 4.2, 1.5, 6.3],
        "C": [800, 150, 400, 210]
    }

    # Create DataFrame
    df = pd.DataFrame(data)

    print("Original DataFrame:")
    print(df)
    print("\nDataFrame Information:")
    print(df.info())

    # Add computed columns
    # Example 1: Column D = Column A * Column B
    df["D"] = df["A"] * df["B"]

    # Example 2: Column E = Column C divided by Column B squared
    df["E"] = df["C"] / (df["B"] ** 2)

    # Example 3: Column F = "Type1" if Column A equals 1, otherwise "Type2"
    df["F"] = df["A"].apply(lambda x: "Type1" if x == 1 else "Type2")

    # Display final DataFrame
    print("\nFinal DataFrame (with computed columns):")
    print(df)

    # Display statistical summary
    print("\nStatistical Summary:")
    print(df.describe())

    # Return DataFrame for further use
    return df


# Example usage
if __name__ == "__main__":
    # Check if pandas is installed
    try:
        df = create_dataframe_with_computed_column()

        # Demonstrate additional pandas operations
        print("\nAdditional pandas operations demonstration:")
        print("-" * 40)

        # Group by Column A and calculate mean
        group_by_a = df.groupby("A").mean()
        print("Mean values grouped by Column A:")
        print(group_by_a)

        # Filter rows where Column D is greater than 5
        filtered_df = df[df["D"] > 5]
        print("\nRows where Column D > 5:")
        print(filtered_df)

    except ImportError:
        print("Error: pandas library not installed")
        print("Please install with 'pip install pandas'")