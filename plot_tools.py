import numpy as np
from matplotlib import pyplot as plt
import plotly.express as px

def visualize_ob(ob, bids, asks, levels=False, cum_volume=True):
    print(f"Symbol: {ob['symbol']}")
    bids = np.array(bids)
    asks = np.array(asks)
    if levels:
        # show bids ands asks only n= levels deep
        n = levels
        if cum_volume:
            plt.plot(bids[:n,0], bids[:n,1].cumsum(), label='Bids', color='green')
            plt.plot(asks[:n,0], asks[:n,1].cumsum(), label='Asks', color='red')
        else:
            plt.plot(bids[:n,0], bids[:n,1], label='Bids', color='green')
            plt.plot(asks[:n,0], asks[:n,1], label='Asks', color='red')
    elif cum_volume:
        plt.plot(bids[:,0], bids[:,1].cumsum(), label='Bids', color='green')
        plt.plot(asks[:,0], asks[:,1].cumsum(), label='Asks', color='red')
    else:
        plt.plot(bids[:,0], bids[:,1], label='Bids', color='green')
        plt.plot(asks[:,0], asks[:,1], label='Asks', color='red')
        
    plt.xlabel('Price')
    plt.ylabel('Cumulative Volume')
    plt.title(f"Order Book for {ob['symbol']}")
    plt.legend()
    plt.show()

def plot_smile(strikes, ivs, EXPIRY_DATE):
    fig = px.line(x = strikes, y = ivs,markers=True,
    title=f'SPY Implied Volatility Smile for {EXPIRY_DATE} Expiry',
    labels={'strike': 'Strike Price', 'iv': 'Implied Volatility'})
    fig.update_layout(template='plotly_white')
    fig.show()  

