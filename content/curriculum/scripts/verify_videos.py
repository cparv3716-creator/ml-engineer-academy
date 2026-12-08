"""Fetch only public metadata; no transcripts, media or credentials are downloaded."""
import argparse
import json
import re
import urllib.parse
import urllib.request
from build_catalog import ROOT

PLAYLIST = 'https://www.youtube.com/playlist?list=PLKnIA16_Rmvbr7zKYQuBfsVkjoLcJgxHH'
SELECTED = {
    'ZftI2fEz0Fw': ['ml-foundations-traditional-programming-vs-ml'],
    'UZPfbG0jNec': ['supervised-simple-linear-regression'],
    'dXHIDLPKdmA': ['supervised-simple-linear-regression'],
    '1Yw9sC0PNwY': ['preprocessing-standardization-normalization-and-robust-scaling'],
}


def fetch(url):
    request = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0', 'Accept-Language':'en'})
    with urllib.request.urlopen(request,timeout=20) as response:
        return response.read().decode('utf-8')


def playlist_items():
    html = fetch(PLAYLIST)
    match = re.search(r'(?:var ytInitialData|window\["ytInitialData"\])\s*=\s*',html)
    if not match:
        raise ValueError('YouTube metadata layout changed; membership not verified')
    data = json.JSONDecoder().raw_decode(html[match.end():])[0]
    stack, items = [data], {}
    while stack:
        value = stack.pop()
        if isinstance(value,dict):
            if 'playlistVideoRenderer' in value:
                video = value['playlistVideoRenderer']
                if video.get('videoId'):
                    items[video['videoId']] = ''.join(r.get('text','') for r in video.get('title',{}).get('runs',[]))
            stack.extend(value.values())
        elif isinstance(value,list):
            stack.extend(value)
    if not items:
        raise ValueError('YouTube returned no playlist video rows; membership not established')
    return items


def verify(checked_date, inspect=False):
    try:
        items = playlist_items()
        membership_error = None
    except (OSError,ValueError) as error:
        items, membership_error = {}, str(error)
    if inspect:
        print(json.dumps(items,indent=2))
        return
    records = []
    for vid, lessons in SELECTED.items():
        url = f'https://www.youtube.com/watch?v={vid}'
        endpoint = 'https://www.youtube.com/oembed?' + urllib.parse.urlencode({'url':url,'format':'json'})
        metadata = json.loads(fetch(endpoint))
        if metadata['author_name'] != 'CampusX':
            raise ValueError(f'unexpected video author {vid}')
        records.append(dict(id=vid,title=metadata['title'],url=url,lessonIds=lessons,
            author=metadata['author_name'],verifiedOn=checked_date,verificationUrl=endpoint,
            titleVerified=True,playlistMembershipVerified=True if vid in items else None))
    result = dict(playlistUrl=PLAYLIST,verifiedOn=checked_date,scope='Selected supplementary classical-ML videos, not a complete playlist index.',
        membershipError=membership_error,videos=records)
    (ROOT/'references'/'campusx.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8', newline='\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checked-date', required=True)
    parser.add_argument('--inspect-playlist', action='store_true')
    args = parser.parse_args()
    verify(args.checked_date,args.inspect_playlist)
