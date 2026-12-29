# Writes index.html (support), privacy.html and delete.html. Run: python3 make.py
MAIL = 'mohamed1.naguib@gmail.com'
UPDATED = '29 December 2026'
def page(file, title, about, body):
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if h == file or (h == "./" and file == "index.html") else ""}>{t}</a>' for h, t in (('./', 'Support'), ('privacy.html', 'Privacy')))
    open(file, 'w').write(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{about}"><link rel="icon" href="icon.png"><link rel="stylesheet" href="style.css"></head>
<body><div class="in"><nav><a href="./"><img src="icon.png" alt="Beyond.me"></a>{nav}</nav>
<main>
{body.strip()}
</main></div></body></html>
''')
mail = f'<a href="mailto:{MAIL}">{MAIL}</a>'
def ask(q, a): return f'<details><summary>{q}</summary><p>{a}</p></details>'

page('index.html', 'Beyond.me support', 'Help with Beyond.me, guided pauses for the working day.', f'''
<h1>How can we help?</h1>
<p>Beyond.me gives you short guided pauses for the working day. Write to us with a question, a problem or an idea.</p>
<p><a class="mail" href="mailto:{MAIL}?subject=Beyond.me">{MAIL}</a></p>
<p class="note">If something went wrong, tell us which phone you have and what you were doing.</p>

<h2>Sessions</h2>
{ask('How long is a session?', 'From 3 to 10 minutes. Quick reset starts a 3-minute pause straight away.')}
{ask('Can I change the background sound?', 'Yes. Tap the sound button during a session to choose another sound, change how loud it is, or turn it off.')}
{ask('Does it keep playing when I lock my phone?', 'Yes. If it stops, please write to us.')}
{ask('Can I listen without internet?', 'A recording is saved on your phone after it has played once. New ones need a connection.')}
{ask('Is the voice a real person?', 'No. Be is an AI voice. We say so in the app too.')}

<h2>Your subscription</h2>
{ask('How do I cancel?', 'On an iPhone, open Settings, tap your name, then Subscriptions, then Beyond.me. On an Android phone, open Google Play, tap your picture, then Payments and subscriptions, then Subscriptions, then Beyond.me. Cancel at least a day before it renews. Deleting the app or your account does not cancel it.')}
{ask('I paid, but it is still locked', 'Sign in with the same Beyond.me account, open the subscription page and tap Restore purchase.')}
{ask('How do I get a refund?', 'The store you paid in handles payments and refunds. For the App Store, ask at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. For Google Play, see <a href="https://support.google.com/googleplay/answer/2479637">Google Play refunds</a>.')}

<h2>Friends</h2>
{ask('How do I add a friend?', 'Open Friends, tap Invite a friend and send them the link. They tap it and say yes. If they are next to you, tap They are next to me and let them scan the QR code. A link works for one person, for 7 days.')}
{ask('What can a friend see?', 'Your name, how many times you paused this week and the kind words you send. Never your topics, how you felt or your notes.')}
{ask('How do I stop sharing?', 'Open Friends, tap the person’s name and tap Stop sharing. It ends for both of you.')}

<h2>Your account</h2>
{ask('How do I delete my account?', 'In the app, open your account and tap Delete account. If you no longer have the app, see <a href="delete.html">how to delete your account</a>. Cancel your subscription separately.')}
{ask('What do you know about me?', 'Our <a href="privacy.html">privacy page</a> lists everything.')}

<h2>When you need more than a pause</h2>
<p>Beyond.me is for everyday work stress. It is not medical care. If stress is affecting your health, please talk to a doctor. If you may be in danger, call your local emergency number now.</p>
''')

page('privacy.html', 'Beyond.me privacy', 'What Beyond.me keeps, where it is kept and how to delete it.', f'''
<h1>Your privacy</h1>
<p class="note">Last updated: {UPDATED}</p>
<p>Beyond.me keeps only what it needs to work. There are no ads and no tracking, we use no analytics, and we do not sell your information.</p>

<h2>What stays on your phone</h2>
<p>Your settings, the list of recordings you have heard, and the recordings saved for listening again. Without an account, your log also stays on your phone only.</p>

<h2>What your account keeps</h2>
<ul>
<li><b>Your email address</b>, from Apple or Google, whichever you sign in with. If you choose Hide My Email with Apple, we only see Apple’s private address.</li>
<li><b>Your name</b>, if you give one. The app uses your first name to greet you.</li>
<li><b>If you sign in with Google:</b> Google also sends us your full name, your account number with Google and a link to your profile picture. They are kept with your account. The app does not show your picture. We cannot see your Google password, emails, contacts or files. Google may also collect technical details, such as your internet (IP) address and rough location from it, your device and how its sign-in is used, to keep sign-in safe and working.</li>
<li><b>Your log:</b> the date, topic and length of each session, and how you felt and your note if you add them. Both are optional.</li>
<li><b>Your work week:</b> the days you have done.</li>
<li><b>Your free pause:</b> when you started it and its topic.</li>
<li><b>Your friends,</b> if you use Friends: who you are connected to, your invitations and any kind word that is waiting to be read.</li>
<li><b>Your subscription:</b> which plan it is, when it started and ends, whether it renews, whether a payment failed or was refunded, and the App Store’s number for the purchase or a scrambled copy of Google Play’s. We never see your card.</li>
</ul>
<p>We use this to run the app, to show you your own log on any phone you sign in on, and to open what you have paid for. How you feel and what you write are personal. We use them only to show them back to you.</p>

<h2>What a friend can see</h2>
<p>Friends is optional. Someone you connect with sees your first name or the name you chose, how many times you paused this week and the kind words you send them. Before they accept your invitation, they see your name. They never see your topics, how you felt or your notes. You can stop sharing at any time on the Friends page. It ends for both of you straight away.</p>

<h2>Where it is kept</h2>
<p>Account information is kept in a database in Frankfurt, Germany, run for us by <a href="https://supabase.com/privacy">Supabase</a>. Like most online services, Supabase also keeps short technical records of connections, such as your internet (IP) address, for security and to fix problems.</p>
<p><a href="https://www.apple.com/legal/privacy/">Apple</a> or <a href="https://policies.google.com/privacy">Google</a> handles payments and signing in, whichever you use. Friends you connect with see only what is listed above. We share your information with nobody else, unless the law requires it.</p>

<h2>What the app never asks for</h2>
<p>Your location, contacts, photos, camera, microphone or the health data on your phone.</p>

<h2>Delete or get your information</h2>
<p>In the app, open your account and tap <b>Delete account</b>. Your account, name, log, work week and friends are deleted straight away. If you subscribed, we keep the purchase record without your name or email, so that a refund is counted correctly. Without the app, <a href="delete.html">you can ask us to do it</a>.</p>
<p>Deleting your account does not cancel your subscription. Do that in the App Store or Google Play.</p>
<p>For a copy of your information, a correction or a question, write to {mail}. You can also complain to the data protection authority where you live.</p>

<h2>Emails to us</h2>
<p>If you write to us, we use your message only to answer you and fix problems. You can ask us to delete it.</p>

<h2>Children</h2>
<p>Beyond.me is made for working adults. We do not knowingly keep information about children.</p>

<h2>Changes</h2>
<p>If what we keep changes, we will update this page and its date first.</p>
''')

page('delete.html', 'Delete your Beyond.me account', 'How to delete your Beyond.me account and what is deleted.', f'''
<h1>Delete your account</h1>
<h2>In the app</h2>
<ol>
<li>Open Beyond.me and tap the round button at the top right.</li>
<li>Tap <b>Delete account</b>.</li>
<li>Tap <b>Delete it for good</b>. It happens straight away and cannot be undone.</li>
</ol>
<h2>Without the app</h2>
<p>Write to us from the email address you sign in with. We will delete the account within 30 days and tell you when it is done.</p>
<p><a class="mail" href="mailto:{MAIL}?subject=Delete%20my%20Beyond.me%20account">{MAIL}</a></p>
<h2>What is deleted</h2>
<p>Your account, email address, name, log, feelings, notes, work week, friends, invitations and kind words.</p>
<h2>What is kept</h2>
<p>If you subscribed, the purchase record: the plan, its dates and the store’s number for it or a scrambled copy. It no longer has your name, email or account. We keep it without an end date, because a refund can come late.</p>
<p>Deleting your account does not cancel your subscription. Do that in the App Store or Google Play.</p>
''')
