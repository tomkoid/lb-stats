from typing import Any
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def process_data(listens: list[dict[str, Any]]) -> pd.DataFrame:
    """Flattens the JSON listen data into a pandas DataFrame."""
    data: list[dict[str, Any]] = []
    for l in listens:
        metadata: dict[str, Any] = l.get("track_metadata", {})
        data.append({
            "listened_at": l.get("listened_at"),
            "artist": metadata.get("artist_name"),
            "track": metadata.get("track_name"),
            "album": metadata.get("release_name")
        })
    
    df: pd.DataFrame = pd.DataFrame(data)
    if not df.empty:
        df['listened_at'] = pd.to_datetime(df['listened_at'], unit='s')
    return df

def generate_graphs(df: pd.DataFrame, username: str) -> None:
    """Generates and saves a 6-panel visualization dashboard."""
    if df.empty:
        print("No data found to plot.")
        return
        
    print("Generating graphs...")
    sns.set_theme(style="whitegrid")
    
    # Specify the figure and axes types for the type checker
    fig: plt.Figure
    axes: Any  # Subplot axes arrays are difficult to statically type in matplotlib
    fig, axes = plt.subplots(3, 2, figsize=(18, 16))
    
    fig.suptitle(f"ListenBrainz Statistics for {username}", fontsize=20, weight='bold', y=0.98)
    fig.subplots_adjust(hspace=0.4, wspace=0.3)

    # 1. Top 10 Artists
    top_artists: pd.Series = df['artist'].value_counts().head(10)
    sns.barplot(x=top_artists.values, y=top_artists.index, ax=axes[0, 0], palette="viridis", hue=top_artists.index, legend=False)
    axes[0, 0].set_title("Top 10 Artists", fontsize=14)
    axes[0, 0].set_xlabel("Listen Count")

    # 2. Top 10 Albums
    df['artist_album'] = df['artist'] + " - " + df['album'].fillna("Unknown")
    top_albums: pd.Series = df[df['album'].notna()]['artist_album'].value_counts().head(10)
    sns.barplot(x=top_albums.values, y=top_albums.index, ax=axes[0, 1], palette="magma", hue=top_albums.index, legend=False)
    axes[0, 1].set_title("Top 10 Albums", fontsize=14)
    axes[0, 1].set_xlabel("Listen Count")

    # 3. Top 10 Tracks
    df['artist_track'] = df['artist'] + " - " + df['track']
    top_tracks: pd.Series = df['artist_track'].value_counts().head(10)
    sns.barplot(x=top_tracks.values, y=top_tracks.index, ax=axes[1, 0], palette="rocket", hue=top_tracks.index, legend=False)
    axes[1, 0].set_title("Top 10 Tracks", fontsize=14)
    axes[1, 0].set_xlabel("Listen Count")

    # 4. Listening Habits by Hour of Day
    hour_counts: pd.Series = df['listened_at'].dt.hour.value_counts().sort_index()
    sns.barplot(x=hour_counts.index, y=hour_counts.values, ax=axes[1, 1], color="skyblue")
    axes[1, 1].set_title("Listening Activity by Hour of Day", fontsize=14)
    axes[1, 1].set_xlabel("Hour (24h format, UTC)")
    axes[1, 1].set_ylabel("Total Listens")

    # 5. Listening Habits by Day of Week
    dow_counts: pd.Series = df['listened_at'].dt.day_name().value_counts()
    days_order: list[str] = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    sns.barplot(x=dow_counts.index, y=dow_counts.values, ax=axes[2, 0], order=days_order, color="lightgreen")
    axes[2, 0].set_title("Listening Activity by Day of Week", fontsize=14)
    axes[2, 0].set_ylabel("Total Listens")
    axes[2, 0].tick_params(axis='x', rotation=45)

    # 6. Listens Over Time (Monthly)
    df.set_index('listened_at', inplace=True)
    monthly_counts: pd.Series = df.resample('ME').size()
    axes[2, 1].plot(monthly_counts.index, monthly_counts.values, marker='o', color="coral", linewidth=2)
    axes[2, 1].set_title("Listen Count Over Time (Monthly)", fontsize=14)
    axes[2, 1].set_ylabel("Listens per Month")
    axes[2, 1].tick_params(axis='x', rotation=45)
    
    output_file: str = f"{username}_listenbrainz_stats.png"
    plt.savefig(output_file, bbox_inches='tight')
    print(f"Graphs successfully saved to {output_file}")
    plt.show()

