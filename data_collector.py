import json
from urllib.parse import urlencode
from urllib.request import urlopen

uri = 'https://review.opendev.org'
xssi_prefix = ")]}'"

def get_changes():
    get_changes_path = '/changes/'
    get_changes_params = {
        'q': 'status:merged AND mergedbefore:"2026-11-30 23:59:59.999" AND mergedafter:"2026-11-01"',
        'n': 100,
        'S': 0,
        # 'o': 'MESSAGES'
    }
    more_changes = True

    while more_changes:
        data = urlencode(get_changes_params)
        with urlopen(uri + get_changes_path + '?' + data) as resp:
            resp_data = resp.read().decode('utf-8')
            
            if resp_data.startswith(xssi_prefix):
                resp_data = resp_data[len(xssi_prefix):]

            changes = json.loads(resp_data)
            more_changes = (len(changes) > 0 and changes[len(changes)-1]['_more_changes'] and changes[len(changes)-1]['_more_changes'] == False)
            if not more_changes:
                more_changes = False
            else:
                get_changes_params['S'] += len(changes)

            for change in changes:
                yield change


def get_change_comments(change_id):
    get_change_comments_path = f'/changes/{change_id}/comments'

    with urlopen(uri + get_change_comments_path) as resp:
        resp_data = resp.read().decode('utf-8')
                    
        if resp_data.startswith(xssi_prefix):
            resp_data = resp_data[len(xssi_prefix):]

        return json.loads(resp_data)

def tshirt_size(change):
    # Based on this discussion in https://issues.gerritcodereview.com/issues/40007892
    insertions = change['insertions']
    deletions = change['deletions']
    total_changes = insertions + deletions

    if total_changes == 0:
        return 'U'
    elif total_changes <= 9:
        return 'XS'
    elif total_changes <= 49:
        return 'S'
    elif total_changes <= 249:
        return 'M'
    elif total_changes <= 999:
        return 'L'
    else:
        return 'XL'

def map_change(change):
    return {
        'triplet_id': change['triplet_id'],
        'subject': change['subject'],
        'owner': change['owner']['_account_id'],
        'project': change['project'],
        'insertions': change['insertions'],
        'deletions': change['deletions'],
        'tshirt_size': tshirt_size(change)
    }

def map_comment(comment, file, owner):
    return {
        'id': comment['id'],
        'author': comment['author']['_account_id'],
        'message': comment['message'],
        'unresolved': comment['unresolved'],
        'file': file,
        'is_owner': True if owner == comment['author']['_account_id'] else False
    }

if __name__ == '__main__':
    data = {}
    for change in get_changes():
        change_id = change['triplet_id']
        data[change_id] = {'comments': [], 'data': map_change(change)}

        comments = get_change_comments(change_id)
        for comment_file, comments in comments.items():
            for comment in comments:
                data[change_id]['comments'].append(map_comment(comment, comment_file, change['owner']['_account_id']))

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
