import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os

# Configuration
OUTPUT_DIR = r"c:\Users\Lenovo\.gemini\antigravity\brain\bc3ceac7-23f0-4f65-9027-a15130e01e01\GoNow_Data_Story"
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = [10, 6]
plt.rcParams['font.size'] = 12

def ensure_dir(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)

def plot_market_diversity():
    # Data from 'App Content, Tags & Rules - Categories & Subs.csv'
    categories = [
        'Beauty & Spa', 'Wellness', 'Dining', 
        'Events/Movies', 'Group Classes', 'Services'
    ]
    # Simulating the sub-category count based on visual inspection of the CSV
    # Beauty: Hair, Nails, Brows, Lashes, Facials, Massage, Removal, Fillers, Body (9)
    # Wellness: Acupuncture, Diet, Chiro, Meditation, Therapy, Yoga (6)
    # Dining: Dine-in, Pick-up (2)
    # Events: Music, Concerts, Theatre, Shows, Movies, Sports, Art (7)
    # Classes: Fitness, Hobby, Recreation, Business, Skills, Education, Culture (7)
    # Services: Personal training, Tutoring, Coaching, Consultations, Home, Car, Auto, Pet (8)
    counts = [9, 6, 2, 7, 7, 8]
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x=counts, y=categories, palette="viridis")
    plt.title('GoNow Market Diversity: Sub-Categories per Vertical', fontsize=16)
    plt.xlabel('Number of Sub-Categories Offering Deals')
    plt.ylabel('Category')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'market_diversity.png'))
    plt.close()

def plot_revenue_opportunity():
    # Based on "Empty chairs are costing you money"
    # Simulating a week of a salon
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    capacity = 100 # potential revenue index
    actual_revenue = [60, 55, 65, 70, 85, 95, 80]
    lost_revenue = [capacity - x for x in actual_revenue]
    
    # GoNow recovery (assuming 50% fill rate of empty spots)
    gonow_revenue = [x * 0.5 for x in lost_revenue]
    remaining_loss = [x * 0.5 for x in lost_revenue]

    bar_width = 0.5
    index = np.arange(len(days))

    plt.figure(figsize=(10, 6))
    p1 = plt.bar(index, actual_revenue, bar_width, label='Standard Revenue', color='#bdc3c7')
    p2 = plt.bar(index, gonow_revenue, bar_width, bottom=actual_revenue, label='GoNow Revenue (Recovered)', color='#2ecc71')
    p3 = plt.bar(index, remaining_loss, bar_width, bottom=[i+j for i,j in zip(actual_revenue, gonow_revenue)], label='Unrecovered Loss', color='#e74c3c', alpha=0.3)

    plt.title('The "Empty Chair" Problem: Revenue Recovery with GoNow', fontsize=16)
    plt.xticks(index, days)
    plt.ylabel('Daily Revenue Potential (%)')
    plt.legend(loc='upper left', bbox_to_anchor=(1, 1))
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'revenue_opportunity.png'))
    plt.close()

def plot_marketplace_flywheel():
    # Simulating the "Chicken and Egg" growth
    months = np.arange(1, 13)
    
    # Supply grows first (Biz Onboarding Strategy)
    active_businesses = [10, 25, 50, 80, 120, 180, 250, 350, 480, 650, 850, 1100]
    
    # Demand follows (Customer Launch)
    dau = [0, 0, 50, 200, 500, 1200, 2500, 5000, 9000, 15000, 25000, 40000]

    fig, ax1 = plt.subplots(figsize=(10, 6))

    color = 'tab:blue'
    ax1.set_xlabel('Month (Post-Launch)')
    ax1.set_ylabel('Active Businesses (Supply)', color=color)
    ax1.plot(months, active_businesses, color=color, linewidth=3, marker='o')
    ax1.tick_params(axis='y', labelcolor=color)
    ax1.grid(False)

    ax2 = ax1.twinx()  # instantiate a second axes that shares the same x-axis

    color = 'tab:orange'
    ax2.set_ylabel('Daily Active Users (Demand)', color=color)  # we already handled the x-label with ax1
    ax2.plot(months, dau, color=color, linewidth=3, linestyle='--', marker='x')
    ax2.tick_params(axis='y', labelcolor=color)
    ax2.grid(False)

    plt.title('The GoNow Flywheel: Supply-Led Growth', fontsize=16)
    fig.tight_layout()  # otherwise the right y-label is slightly clipped
    plt.savefig(os.path.join(OUTPUT_DIR, 'marketplace_flywheel.png'))
    plt.close()

def plot_nurture_timeline():
    # Visualizing the 30-Day Nurture Campaign (from Email Marketing Playbook)
    days = [0, 2, 4, 6, 8, 11, 14, 17, 19]
    labels = [
        "Welcome", "Value Prop", "Preferences", "Social Proof", 
        "Referral Ask", "Founder Story", "Launch Countdown", "Deal Preview", "Last Call"
    ]
    
    plt.figure(figsize=(10, 3))
    # Event plot requires a list of lists if using multiple rows, but here just one.
    plt.eventplot(days, orientation='horizontal', colors='#2980b9', linelengths=0.8)
    
    # Simple line
    plt.hlines(0, -1, 21, colors='#bdc3c7')
    
    # Annotations
    for d, l in zip(days, labels):
        plt.text(d, 0.5, f"Day {d}", ha='center', fontsize=9, fontweight='bold')
        # Alternating height for readability
        height = -0.6 if d % 2 == 0 else -1.0
        plt.text(d, height, l, ha='center', fontsize=8, rotation=45)

    plt.title('Marketing Pulse: The 30-Day Nurture Sequence', fontsize=14)
    plt.axis('off') # Hide axes
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'nurture_timeline.png'))
    plt.close()

def plot_revenue_split():
    # Visualizing the Economics of a $100 Deal
    labels = 'Seller Share ($70)', 'GoNow Commission ($27)', 'Stripe Fees ($3)'
    sizes = [70, 27, 3]
    colors = ['#2ecc71', '#3498db', '#95a5a6']
    explode = (0.1, 0, 0)  # offset the seller slice

    plt.figure(figsize=(7, 7))
    plt.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.1f%%', shadow=True, startangle=140)
    plt.title('Economics of a $100 Transaction', fontsize=14)
    plt.axis('equal')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'revenue_split.png'))
    plt.close()


def plot_user_funnel():
    # Visualizing the User Journey Funnel (from KPIs)
    stages = ['Session Start', 'View Category', 'View Deal', 'Add to Cart', 'Purchase']
    values = [10000, 6000, 3000, 900, 270] 
    
    y_pos = np.arange(len(stages))

    plt.figure(figsize=(10, 6))
    plt.barh(y_pos, values, align='center', color='#9b59b6')
    plt.yticks(y_pos, stages)
    plt.gca().invert_yaxis()  # labels read top-to-bottom
    plt.xlabel('Users')
    plt.title('Target Growth Funnel: Where users drop off', fontsize=14)
    
    # Add conversion % labels
    for i, v in enumerate(values):
        if i == 0: continue
        prev = values[i-1]
        pct = round((v/prev)*100, 1)
        plt.text(v + 100, i, f"{pct}% conv", color='black', va='center')

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'user_funnel.png'))
    plt.close()

if __name__ == "__main__":
    ensure_dir(OUTPUT_DIR)
    plot_market_diversity()
    plot_revenue_opportunity()
    plot_marketplace_flywheel()
    plot_nurture_timeline()
    plot_revenue_split()
    plot_user_funnel()
    print(f"Charts generated in {OUTPUT_DIR}")
