from flask import Flask, render_template, request, g, session, redirect, url_for, flash
import sqlite3
from time import strftime
from random import randint
import os
app = Flask(__name__)
app.secret_key = 'your_secret_key_here'
DATABASE = 'himalayan_database.db'

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_connection(exception):
    db = g.pop('db', None)
    if db is not None:
        db.close()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/members')
def members():
    db = get_db()
    query = '''
        SELECT
            m.membid,
            m.fname,
            m.lname,
            m.sex,
            i.description AS injury,
            c.country_name,
            s.description AS status,
            m.image
        FROM members m
        LEFT JOIN injury_types i ON m.injurytype = i.type_id
        LEFT JOIN countries c ON m.citizen = c.country_code
        LEFT JOIN status s ON m.status_code = s.status_code
        GROUP BY m.membid, m.fname, m.lname, m.sex, i.description, c.country_name, s.description, m.image
    '''
    members_data = db.execute(query).fetchall()

    members = []
    for member in members_data:
        image = member['image']
        image_path = os.path.join('static', 'images', image) if image else ''     
        if not image or not os.path.exists(image_path):
            fallback_image = f"{member['fname']}.jpg"
            fallback_path = os.path.join('static', 'images', fallback_image)
            if os.path.exists(fallback_path):
                image = fallback_image
            else:
                image = 'default.jpg'
        member_dict = dict(member)
        member_dict['final_image'] = image
        members.append(member_dict)

    if not members:
        flash('No members found.', 'warning')

    return render_template('members.html', members=members)

@app.route('/members/<int:member_id>', methods=['GET', 'POST'])
def member_detail(member_id):
    db = get_db()

    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add_comment':
            content = request.form.get('content')
            parent_id = request.form.get('parent_id')
            db.execute(
                'INSERT INTO member_comments (member_id, parent_comment_id, content) VALUES (?, ?, ?)',
                (member_id, parent_id, content)
            )
            db.commit()
        elif action == 'edit_comment':
            comment_id = request.form.get('comment_id')
            new_content = request.form.get('new_content')
            db.execute(
                'UPDATE member_comments SET content = ? WHERE comment_id = ?',
                (new_content, comment_id)
            )
            db.commit()
        elif action == 'delete_comment':
            comment_id = request.form.get('comment_id')
            db.execute('DELETE FROM member_comments WHERE comment_id = ?', (comment_id,))
            db.commit()

    member = db.execute('''
        SELECT
            m.membid,
            m.fname,
            m.lname,
            m.sex,
            i.description AS injury,
            c.country_name,
            s.description AS status,
            e.expid,
            e.peakid,
            p.name AS peak_name,
            m.image
        FROM members m
        LEFT JOIN injury_types i ON m.injurytype = i.type_id
        LEFT JOIN countries c ON m.citizen = c.country_code
        LEFT JOIN status s ON m.status_code = s.status_code
        LEFT JOIN expeditions e ON m.expid = e.expid
        LEFT JOIN peaks p ON e.peakid = p.peakid
        WHERE m.membid = ?
        LIMIT 1
    ''', (member_id,)).fetchone()

    if member:
        image = member['image']
        image_path = os.path.join('static', 'images', image) if image else ''
        if not image or not os.path.exists(image_path):
            fallback_image = f"{member['fname']}.jpg"
            fallback_path = os.path.join('static', 'images', fallback_image)
            final_image = fallback_image if os.path.exists(fallback_path) else 'default.jpg'
        else:
            final_image = image
        member = dict(member)
        member['final_image'] = final_image

    comments = db.execute(
        "SELECT * FROM member_comments WHERE member_id = ? ORDER BY comment_id ASC",
        (member_id,)
    ).fetchall()

    return render_template('member_detail.html', member=member, comments=comments)


@app.route('/members/<int:member_id>/comments/<int:comment_id>/edit', methods=['GET', 'POST'])
def edit_member_comment(member_id, comment_id):
    db = get_db()

    comment = db.execute(
        'SELECT * FROM member_comments WHERE comment_id = ?', (comment_id,)
    ).fetchone()

    if not comment:
        return "<h1>Comment not found.</h1>", 404

    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'update_comment':
            new_content = request.form.get('new_content')
            db.execute(
                'UPDATE member_comments SET content = ? WHERE comment_id = ?',
                (new_content, comment_id)
            )
            db.commit()
        elif action == 'delete_comment':
            db.execute('DELETE FROM member_comments WHERE comment_id = ?', (comment_id,))
            db.commit()

        return redirect(url_for('member_detail', member_id=member_id))

    return render_template('edit_comment.html', comment=comment, member_id=member_id)

@app.route('/members/new', methods=['GET', 'POST'])
def create_member():
    db = get_db()

    if request.method == 'POST':
        fname = request.form['fname']
        lname = request.form['lname']
        sex = request.form['sex']
        injurytype = request.form.get('injurytype') or None
        citizen = request.form.get('citizen') or None
        status_code = request.form.get('status_code') or None
        image = request.form.get('image', '').strip()
        if not image:
            image = 'default.jpg'
        season = int(request.form['season'])
        peakid = request.form['peakid']
        expedition_number = request.form['expedition_number']

        new_expid = f"{peakid}{expedition_number}"

        existing_expid = db.execute(
            'SELECT expid FROM expeditions WHERE expid = ?',
            (new_expid,)
        ).fetchone()

        if existing_expid:
            flash(f'Expedition ID {new_expid} already exists! Please choose a different number.', 'error')
            return redirect(url_for('create_member'))

        db.execute('''
            INSERT INTO expeditions (expid, peakid, year, season)
            VALUES (?, ?, strftime('%Y', 'now'), ?)
        ''', (new_expid, peakid, season))
        db.commit()

        db.execute('''
            INSERT INTO members (expid, fname, lname, sex, injurytype, citizen, status_code, image)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (new_expid, fname, lname, sex, injurytype, citizen, status_code, image))
        db.commit()

        flash('New member created successfully!', 'success')
        return redirect(url_for('members'))

    injuries = db.execute('SELECT type_id, description FROM injury_types').fetchall()
    countries = db.execute('SELECT country_code, country_name FROM countries ORDER BY country_name').fetchall()
    statuses = db.execute('SELECT status_code, description FROM status').fetchall()
    seasons = db.execute('SELECT season_id, name FROM seasons').fetchall()
    peaks = db.execute('SELECT peakid, name FROM peaks').fetchall()

    return render_template(
        'new_member.html',
        injuries=injuries,
        countries=countries,
        statuses=statuses,
        seasons=seasons,
        peaks=peaks
    )

@app.route('/delete_member/<int:membid>', methods=['GET', 'POST'])
def delete_member(membid):
    db = get_db()
    if request.method == 'POST':
        db.execute('DELETE FROM members WHERE membid = ?', (membid,))
        db.commit()
        flash('Member deleted successfully!', 'success')
        return redirect(url_for('members'))
    else:
        return redirect(url_for('member_detail', member_id=membid))

@app.route('/peaks')
def peaks():
    db = get_db()
    query = '''
        SELECT DISTINCT
            p.peakid,
            p.name,
            p.height
        FROM peaks p
    '''
    peaks_data = db.execute(query).fetchall()
    filtered_peaks = [peak for peak in peaks_data if peak['peakid']]
    return render_template('peaks.html', peaks=filtered_peaks)

@app.route('/peaks/<peakid>', methods=['GET', 'POST'])
def peak_detail(peakid):
    db = get_db()
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add_comment':
            content = request.form.get('content')
            parent_id = request.form.get('parent_id')
            db.execute(
                'INSERT INTO peak_comments (peak_id, parent_comment_id, content) VALUES (?, ?, ?)',
                (peakid, parent_id, content)
            )
            db.commit()
        elif action == 'edit_comment':
            comment_id = request.form.get('comment_id')
            new_content = request.form.get('new_content')
            db.execute(
                'UPDATE peak_comments SET content = ? WHERE comment_id = ?',
                (new_content, comment_id)
            )
            db.commit()
        elif action == 'delete_comment':
            comment_id = request.form.get('comment_id')
            db.execute('DELETE FROM peak_comments WHERE comment_id = ?', (comment_id,))
            db.commit()

    peak = db.execute('''
        SELECT p.peakid, p.name, p.height, c.country_name
        FROM peaks p
        LEFT JOIN expeditions e ON p.peakid = e.peakid
        LEFT JOIN countries c ON c.country_code = 'NP'
        WHERE p.peakid = ?
        LIMIT 1
    ''', (peakid,)).fetchone()

    if not peak:
        return "<h1>Peak not found.</h1>", 404

    climbers = db.execute('''
        SELECT m.membid, m.fname, m.lname
        FROM members m
        LEFT JOIN expeditions e ON m.expid = e.expid
        WHERE e.peakid = ?
    ''', (peakid,)).fetchall()

    comments = db.execute('''
        SELECT * FROM peak_comments WHERE peak_id = ? ORDER BY created_at ASC
    ''', (peakid,)).fetchall()

    return render_template('peak_detail.html', peak=peak, climbers=climbers, comments=comments)

@app.route('/peaks/<peakid>/comments/<int:comment_id>/edit', methods=['GET', 'POST'])
def edit_peak_comment(peakid, comment_id):
    db = get_db()

    comment = db.execute(
        'SELECT * FROM peak_comments WHERE comment_id = ?', (comment_id,)
    ).fetchone()

    if not comment:
        return "<h1>Comment not found.</h1>", 404

    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'update_comment':
            new_content = request.form.get('new_content')
            db.execute(
                'UPDATE peak_comments SET content = ? WHERE comment_id = ?',
                (new_content, comment_id)
            )
            db.commit()
        elif action == 'delete_comment':
            db.execute('DELETE FROM peak_comments WHERE comment_id = ?', (comment_id,))
            db.commit()

        return redirect(url_for('peak_detail', peakid=peakid))

    return render_template('edit_comment.html', comment=comment, member_id=None, peakid=peakid)

@app.route('/seasons')
def seasons():
    db = get_db()
    query = """
        SELECT
            s.season_id,
            s.name AS season_name,
            COALESCE(climber_counts.count, 0) AS climber_count
        FROM seasons s
        LEFT JOIN (
            SELECT
                e.season,
                COUNT(DISTINCT m.membid) AS count
            FROM expeditions e
            LEFT JOIN members m ON e.expid = m.expid
            GROUP BY e.season
        ) AS climber_counts ON s.season_id = climber_counts.season
        ORDER BY s.season_id
    """
    rows = db.execute(query).fetchall()

    season_images = {
        'Winter': 'Winter.jpg',
        'Spring': 'Spring.jpg',
        'Summer': 'Summer.jpg',
        'Autumn': 'Autumn.jpg',
    }

    seasons = []
    for r in rows:
        seasons.append({
            'id':    r['season_id'],
            'name':  r['season_name'],
            'count': r['climber_count'],
            'img':   season_images.get(r['season_name'], 'default.jpg')
        })

    return render_template('seasons.html', seasons=seasons)

@app.route('/seasons/<int:season_id>')
def season_detail(season_id):
    db = get_db()

    season = db.execute(
        "SELECT name FROM seasons WHERE season_id = ?", 
        (season_id,)
    ).fetchone()
    if not season:
        return "<h1>Season not found.</h1>", 404

    query = """
      SELECT 
        m.membid, 
        m.fname, 
        m.lname, 
        p.peakid, 
        p.name AS peak_name
      FROM members m
      LEFT JOIN expeditions e ON m.expid   = e.expid
      LEFT JOIN peaks      p ON e.peakid   = p.peakid
      WHERE e.season = ?
      ORDER BY m.lname, m.fname
    """
    climbers = db.execute(query, (season_id,)).fetchall()

    return render_template(
      'season_detail.html', 
      climbers=climbers, 
      season_name=season['name']
    )

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory('static', filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80, debug=True)
