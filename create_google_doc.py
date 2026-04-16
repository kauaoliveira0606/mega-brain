import os
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

SCOPES = [
    'https://www.googleapis.com/auth/documents',
    'https://www.googleapis.com/auth/drive'
]

BASE = os.path.dirname(os.path.abspath(__file__))
CREDS_FILE = os.path.join(BASE, 'credentials.json')
TOKEN_FILE = os.path.join(BASE, 'token.json')

def get_creds():
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CREDS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(TOKEN_FILE, 'w') as f:
            f.write(creds.to_json())
    return creds

creds = get_creds()
docs = build('docs', 'v1', credentials=creds)
drive = build('drive', 'v3', credentials=creds)

doc = docs.documents().create(body={'title': 'Rewire Elite — Weekly Performance Report (Mar 29 – Apr 4)'}).execute()
doc_id = doc['documentId']

NAVY       = {'red': 0.11, 'green': 0.18, 'blue': 0.31}
STEEL_BLUE = {'red': 0.20, 'green': 0.37, 'blue': 0.60}
MID_GRAY   = {'red': 0.35, 'green': 0.35, 'blue': 0.35}
LIGHT_GRAY = {'red': 0.60, 'green': 0.60, 'blue': 0.60}
GREEN_TEXT = {'red': 0.13, 'green': 0.45, 'blue': 0.25}
RED_TEXT   = {'red': 0.70, 'green': 0.10, 'blue': 0.10}

requests = []

def insert(text):
    requests.append({'insertText': {'location': {'index': 1}, 'text': text + '\n'}})
    return len(text)

def style_text(start, end, bold=False, italic=False, size=12, color=None, font='Georgia'):
    ts = {
        'bold': bold,
        'italic': italic,
        'fontSize': {'magnitude': size, 'unit': 'PT'},
        'weightedFontFamily': {'fontFamily': font},
    }
    fields = 'bold,italic,fontSize,weightedFontFamily'
    if color:
        ts['foregroundColor'] = {'color': {'rgbColor': color}}
        fields += ',foregroundColor'
    requests.append({'updateTextStyle': {
        'range': {'startIndex': start, 'endIndex': end},
        'textStyle': ts,
        'fields': fields
    }})

def style_para(start, end, alignment='START', space_before=6, space_after=4, indent=0, named_style='NORMAL_TEXT'):
    ps = {
        'alignment': alignment,
        'spaceAbove': {'magnitude': space_before, 'unit': 'PT'},
        'spaceBelow': {'magnitude': space_after, 'unit': 'PT'},
        'namedStyleType': named_style,
    }
    fields = 'alignment,spaceAbove,spaceBelow,namedStyleType'
    if indent:
        ps['indentStart'] = {'magnitude': indent, 'unit': 'PT'}
        fields += ',indentStart'
    requests.append({'updateParagraphStyle': {
        'range': {'startIndex': start, 'endIndex': end},
        'paragraphStyle': ps,
        'fields': fields
    }})

def bold_phrases(paragraph_text, phrases):
    for phrase in phrases:
        offset = paragraph_text.find(phrase)
        if offset >= 0:
            requests.append({'updateTextStyle': {
                'range': {'startIndex': 1 + offset, 'endIndex': 1 + offset + len(phrase)},
                'textStyle': {'bold': True},
                'fields': 'bold'
            }})

def body(text, color=None, bold_list=None, space_before=4, space_after=6):
    n = insert(text)
    style_text(1, n+1, size=12, color=color or MID_GRAY, font='Georgia')
    if bold_list:
        bold_phrases(text, bold_list)
    style_para(1, n+2, space_before=space_before, space_after=space_after)

def action(text):
    n = insert(text)
    style_text(1, n+1, italic=True, size=11, color=STEEL_BLUE, font='Georgia')
    style_para(1, n+2, space_before=4, space_after=8, indent=18)

def metrics(text, color=None):
    n = insert(text)
    style_text(1, n+1, bold=True, size=11, color=color or STEEL_BLUE, font='Georgia')
    style_para(1, n+2, space_before=6, space_after=6)

def h1(text):
    n = insert(text)
    style_text(1, n+1, bold=True, size=13, color=NAVY, font='Georgia')
    style_para(1, n+2, space_before=18, space_after=6, named_style='HEADING_1')

def h2(text):
    n = insert(text)
    style_text(1, n+1, bold=True, size=13, color=NAVY, font='Georgia')
    style_para(1, n+2, space_before=16, space_after=6, named_style='HEADING_2')

def h3(text, color=None):
    n = insert(text)
    style_text(1, n+1, bold=True, size=12, color=color or STEEL_BLUE, font='Georgia')
    style_para(1, n+2, space_before=12, space_after=4, named_style='HEADING_3')

def spacer():
    insert('')

# ── Build in reverse ──────────────────────────────────────────────────────────

# FOOTER
n = insert('KOconsultings  ·  Confidential  ·  April 6, 2026')
style_text(1, n+1, italic=True, size=9, color=LIGHT_GRAY, font='Georgia')
style_para(1, n+2, alignment='CENTER', space_before=24, space_after=4)

spacer()

# BOTTOM LINE
body('The path forward is straightforward — execute on the three actions above and the numbers move.',
     bold_list=['execute on the three actions above and the numbers move.'])

body('The constraint right now is not conversion quality. It\'s volume and consistency: '
     'fewer people are coming through the top of the funnel, and the post-booking sequence '
     'is letting some fall off before they ever get on a call.',
     bold_list=['The constraint right now is not conversion quality.'])

body('The closers are doing their job. When people show up, they buy — and the average deal '
     'size grew throughout the week, from $2,749 to over $3,100. Both problems are diagnosed. '
     'Both have clear fixes.',
     bold_list=['Both problems are diagnosed. Both have clear fixes.'])

h2('Bottom Line')
spacer()

# LEVER 3
action('Action: Audit the first 2 minutes of the VSL. If the hook, proof point, and mechanism '
       'are not all present before the 2-minute mark, recut the opening. This is a targeted edit — not a full rewrite.')

body('The hook, a credibility signal, and the mechanism all need to land before the 2-minute mark. '
     'If any of those are missing or delayed, viewers drop off.',
     bold_list=['The hook, a credibility signal, and the mechanism all need to land before the 2-minute mark.'])

body('The VSL play rate is healthy — 26% to 43% of page visitors are clicking play. '
     'The problem is what happens after they press play. '
     'The watch-through rate is sitting at 15% to 25%, against a target of 40%. '
     'That gap tells us the VSL is losing people before they reach the call-to-action.',
     bold_list=['watch-through rate is sitting at 15% to 25%, against a target of 40%.'])

metrics('VSL Play Rate: 26%–43%   |   Watch-Through Rate: 15%–25%   |   Target: 40%')

h3('3. The Sales Video Is Losing People Too Early')
spacer()

# LEVER 2
action('Action: Fix the technical deliverability issue first (domain/DNS configuration in Close CRM). '
       'Once emails are landing in inboxes, rewrite the confirmation email — new subject line, '
       'new body that builds anticipation, and a clear reminder of what they will get out of the call.')

body('There is no consistency because the primary touchpoint is unreliable. '
     'Until deliverability is fixed, nothing else in the post-booking sequence can work.',
     bold_list=['Until deliverability is fixed, nothing else in the post-booking sequence can work.'])

body('This is what is driving the show rate volatility: 20% one day, 83% the next. '
     'The emails are going to spam or being filtered before they reach the inbox.',
     bold_list=['show rate volatility: 20% one day, 83% the next.'])

body('When someone books a call, they receive a confirmation email. '
     'That email is the single most important touchpoint between booking and showing up. '
     'Right now, it is not being opened. '
     'Open rates this week ranged from 9% to 17%, against a benchmark of 50%. '
     'This is not a copy problem — it is a deliverability problem.',
     bold_list=[
         'Open rates this week ranged from 9% to 17%, against a benchmark of 50%.',
         'This is not a copy problem — it is a deliverability problem.',
     ])

metrics('Email Open Rate: 9%–17%   |   Target: 50%   |   Email CTR: 0%–4%   |   Target: 15%   |   Show Rate: 20%–83%   |   Target: 70%')

h3('2. Post-Booking Emails Are Not Reaching People')
spacer()

# LEVER 1
action('Action: Launch 3–5 new creatives this week. New hooks, new angles, new openers — '
       'tested against the current best performer immediately. '
       'The creative library already has 30 locked ads to pull from. This is an execution sprint, not a brainstorm.')

body('We are spending the same budget and getting a fraction of the output. '
     'This is the most urgent problem on the board — every day it goes unfixed, '
     'volume shrinks and cost compounds.',
     bold_list=['This is the most urgent problem on the board'])

body('As a result, the cost to get one person to click rose from $4.12 to $5.68 — and is still climbing. '
     'The number of completed applications collapsed from 37 on Sunday to just 9 on Saturday, '
     'while the cost per qualified application went from $20 to $83.',
     bold_list=[
         'collapsed from 37 on Sunday to just 9 on Saturday',
         'cost per qualified application went from $20 to $83',
     ])

body('Creative fatigue happens when the same people see the same ad too many times — they stop paying attention. '
     'The data shows this happening in real time. '
     'Hook rate dropped from 27% on Sunday to 22% by Saturday, against a goal of 40%.',
     bold_list=['Hook rate dropped from 27% on Sunday to 22% by Saturday, against a goal of 40%.'])

metrics('Hook Rate: 27% → 22% (goal: 40%)   |   CPC: $4.12 → $5.68 (goal: $1.00)   |   Applications: 37 → 9   |   Cost Per Qualified App: $20 → $83',
        color=RED_TEXT)

h3('1. Ad Creative Is Burning Out — Most Urgent')
h2('3 Things That Need to Be Fixed')
spacer()

# WHAT'S WORKING
body('The foundation is solid. The issue is not what happens on the call.',
     bold_list=['The foundation is solid. The issue is not what happens on the call.'])

body('Average deal size (AOV) climbed throughout the week, from $2,749 on Sunday to $3,104 by Thursday — '
     'a 13% increase in a single week. This tells us the offer is resonating, '
     'the closers are presenting it well, and the market is willing to pay.',
     bold_list=['from $2,749 on Sunday to $3,104 by Thursday — a 13% increase in a single week'])

body('When the right person shows up to their call, they are buying — and buying at a higher price than before. '
     'Close rate held between 40% and 50% on days with shows, which meets or beats target.',
     bold_list=['Close rate held between 40% and 50% on days with shows'])

metrics('Close Rate: 40%–50% on days with shows   |   Goal: 40% ✓   |   AOV: $2,749 → $3,104   |   Cash Collected: $200–$9,000/day   |   Goal: $5,000/day',
        color=GREEN_TEXT)

h2('What Is Working')
spacer()

# OVERVIEW
body('Both issues are identified, and the fixes are in motion.',
     bold_list=['Both issues are identified, and the fixes are in motion.'])

body('The problem is getting enough of the right people into the pipeline '
     'and ensuring they follow through on their booked calls.')

body('The short version: the offer converts well when the right people show up.',
     bold_list=['the offer converts well when the right people show up'])

body('This report covers Rewire Elite Performance for the week of March 29 to April 4, 2026. '
     'It breaks down performance across the full funnel — from ad spend and creative '
     'through to booked calls, show rate, and closed revenue.')

h2('Overview')
spacer()

# HEADER
n = insert('Prepared by KOconsultings  ·  Confidential')
style_text(1, n+1, size=10, color=LIGHT_GRAY, font='Georgia')
style_para(1, n+2, space_before=2, space_after=6)

n = insert('Weekly Performance Report  ·  March 29 – April 4, 2026')
style_text(1, n+1, size=13, color=STEEL_BLUE, font='Georgia')
style_para(1, n+2, space_before=4, space_after=2, named_style='HEADING_3')

n = insert('Rewire Elite Performance')
style_text(1, n+1, bold=True, size=26, color=NAVY, font='Georgia')
style_para(1, n+2, space_before=10, space_after=2, named_style='TITLE')

docs.documents().batchUpdate(documentId=doc_id, body={'requests': requests}).execute()

drive.permissions().create(
    fileId=doc_id,
    body={'type': 'anyone', 'role': 'reader'}
).execute()

print(f'https://docs.google.com/document/d/{doc_id}/edit')
