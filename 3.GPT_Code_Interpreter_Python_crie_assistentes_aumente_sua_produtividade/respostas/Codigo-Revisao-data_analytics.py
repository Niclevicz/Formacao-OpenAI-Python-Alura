
import pandas as pd

class DataAnalytics:
    """
    A class to perform data analysis on a given pandas DataFrame.
    """

    def __init__(self, data: pd.DataFrame):
        self.data = data

    def get_top_channel_by_viewers(self, top_n=10):
        """
        Returns the top N channels by viewers.

        Parameters:
        top_n (int): The number of top channels to return.

        Returns:
        DataFrame: A DataFrame containing the top channels and their corresponding watch time.
        """
        result = self.data.groupby('Channel')['Watch time(Minutes)'].sum().nlargest(top_n)
        return result
