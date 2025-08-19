import pandas as pd
import mplfinance as mpf
import matplotlib.pyplot as plt
import gc



def createOneChart(
        tradingDates: list[str], 
        closes: list[float], 
        volumes: list[float],
        opens: list[float],
        highs: list[float],
        lows: list[float],
        movingAverages: list[float],
        lookbackDays: int, folderPath: str, fileName: str,
        forceClean: bool = False
    ):
    try:
        dfChart = pd.DataFrame({
            "tradingDate": tradingDates,
            "close": closes,
            "volume": volumes,
            "open": opens,
            "high": highs,
            "low": lows,
            "movingAverage": movingAverages
        })
        dfChart["tradingDate"] = pd.to_datetime(dfChart["tradingDate"])
        dfChart = dfChart.set_index("tradingDate")
        

        figsize=(1.5,3.2)
        if lookbackDays == 20: 
            figsize= (6, 6.4)

        fig, axlist = mpf.plot(
            dfChart,
            volume = True,
            style = mpf.make_mpf_style(
                base_mpf_style = "nightclouds", 
                marketcolors = mpf.make_marketcolors(up = "w", down = "w", inherit = True,)
            ),
            axisoff = True,
            update_width_config = dict(
                line_width = 0.8,
                volume_width = 0.3,
                volume_linewidth = 0,
                ohlc_linewidth = 2,
                ohlc_ticksize = 0.5,
            ),
            addplot = mpf.make_addplot(movingAverages, color = "w", linestyle="-"),
            figsize=figsize,
            returnfig=True,
        )
        fig.tight_layout()
        axlist[0].set_xlim(-0.5, len(dfChart)-0.5)
        fig.savefig(
            f"{folderPath}/{fileName}.png",
            dpi=300, 
            bbox_inches="tight",
            pad_inches=0, 
        )
    finally:
        plt.close(fig)
        if forceClean:
            gc.collect()