from flask import render_template, abort
from models import courses

def index():
    return render_template('index.html', courses=courses)

def course(course_id):
    try:
        c = courses[int(course_id) - 1]
    except (ValueError, IndexError):
        abort(404)
    return render_template('course.html', course=c)