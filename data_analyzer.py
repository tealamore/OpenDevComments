import json
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

with open('data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

BOT_IDS = {22348}  # Zuul
for datum in data.values():
    datum['comments'] = [c for c in datum['comments']
                         if c['author']['_account_id'] not in BOT_IDS]

def histogram_tshirt_sizes(data):
    tshirt_sizes = [datum['data']['tshirt_size'] for datum in data.values()]
    tshirt_sizes = np.array(tshirt_sizes)

    plt.figure(figsize=(10, 6))
    sns.countplot(x=tshirt_sizes, order=['U', 'XS', 'S', 'M', 'L', 'XL'])
    plt.xlabel('T-Shirt Sizes')
    plt.ylabel('Frequency')
    plt.title('Frequency Distribution of T-Shirt Sizes')

    plt.savefig('figures/tshirt_sizes_histogram.png')

def barplot_average_comments_by_tshirt_size(data):
    df = pd.DataFrame([
    {
        'id': change_id,
        'tshirt_size': datum['data']['tshirt_size'],
        'modification': datum['data']['deletions'] + datum['data']['insertions'],
        'comment_count': len(datum['comments']),
    }
    for change_id, datum in data.items()])

    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x='tshirt_size', y='comment_count',
            order=['U', 'XS', 'S', 'M', 'L', 'XL'])
    plt.xlabel('T-Shirt Sizes')
    plt.ylabel('Average Number of Comments')
    plt.title('Average Number of Comments by T-Shirt Size') 
    plt.savefig('figures/tshirt_sizes_barplot.png')

    print(df['modification'].corr(df['comment_count'], method='spearman'))

def histogram_number_of_comments(data):
    number_of_comments = [len(datum['comments']) for datum in data.values()]

    number_of_comments = np.array(number_of_comments)

    plt.figure(figsize=(10, 6))
    sns.histplot(number_of_comments, bins=6, kde=True)
    plt.xlabel('Number of Comments')
    plt.ylabel('Frequency')
    plt.title('Frequency Distribution of Number of Comments')

    plt.savefig('figures/number_of_comments_histogram.png')

def comments_by_repo(data):
    df = pd.DataFrame([
    {
        'id': change_id,
        'repo': datum['data']['project'],
        'comment_count': len(datum['comments']),
    }
    for change_id, datum in data.items()])

    top = df['repo'].value_counts().index[:10]
    subset = df[df['repo'].isin(top)]

    plt.figure(figsize=(10, 6))

    ax = sns.stripplot(data=subset, x='repo', y='comment_count', alpha=0.5)
    ax.tick_params(axis='x', rotation=45)

    plt.xlabel('Repository')
    plt.ylabel('Number of Comments')
    plt.title('Comments by Repository')
    plt.tight_layout()
    plt.savefig('figures/comments_by_repo_stripplot.png')

def comments_by_commenter(data):
    commenter_data = {}
    for change_id, datum in data.items():
        comments = datum['comments']
        for comment in comments:
            commenter = comment['author']['_account_id']
            
            key = (change_id, commenter)
            if key not in commenter_data:
                commenter_data[key] = 0
            
            commenter_data[key] += 1

    df = pd.DataFrame(
        [{'change': c, 'commenter': a, 'comments_left': n}
         for (c, a), n in commenter_data.items()])

    top = df['commenter'].value_counts().index[:10]
    subset = df[df['commenter'].isin(top)]

    plt.figure(figsize=(10, 6))
    sns.stripplot(data=subset, x='commenter', y='comments_left', alpha=0.5)
    plt.xlabel('Commenter')
    plt.ylabel('Number of Comments')
    plt.title('Comments by Commenter')
    plt.tight_layout()
    plt.savefig('figures/comments_by_commenter_stripplot.png')

def correlation_analysis(data):
    df = pd.DataFrame([
    {
        'comment_count': len(datum['comments']),
        'insertions': datum['data']['insertions'],
        'deletions': datum['data']['deletions'],
        'modification': datum['data']['deletions'] + datum['data']['insertions'],
        'revision_number': datum['data']['current_revision_number'],
        'commenter_count': len(set(comment['author']['_account_id'] for comment in datum['comments'])),
    }
    for _, datum in data.items()])

    correlation_matrix = df.corr(method = 'spearman')
    plt.figure(figsize=(14, 8))
    sns.heatmap(correlation_matrix, annot=True, fmt=".2f")
    plt.title('Correlation Heatmap of Comment Count and Change Characteristics')
    plt.savefig('figures/correlation_heatmap.png')

if __name__ == '__main__':
    histogram_tshirt_sizes(data)
    barplot_average_comments_by_tshirt_size(data)
    histogram_number_of_comments(data)
    comments_by_repo(data)
    comments_by_commenter(data)
    correlation_analysis(data)
