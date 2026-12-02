from flask import Flask, render_template, request, redirect, url_for, flash, Response
import sqlite3, os, csv, io
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'instance', 'gestion_operativa.db')
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'cambiar-esta-clave-en-produccion')

STATUSES = ['Pendiente', 'En proceso', 'En revisión', 'Finalizada', 'Cancelada']
PRIORITIES = ['Baja', 'Media', 'Alta', 'Crítica']

def db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with db() as con:
        con.executescript('''
        CREATE TABLE IF NOT EXISTS operations (
          id INTEGER PRIMARY KEY AUTOINCREMENT, code TEXT UNIQUE NOT NULL,
          title TEXT NOT NULL, process TEXT NOT NULL, responsible TEXT NOT NULL,
          status TEXT NOT NULL DEFAULT 'Pendiente', priority TEXT NOT NULL DEFAULT 'Media',
          due_date TEXT, description TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS incidents (
          id INTEGER PRIMARY KEY AUTOINCREMENT, code TEXT UNIQUE NOT NULL,
          operation_id INTEGER, title TEXT NOT NULL, detail TEXT NOT NULL,
          priority TEXT NOT NULL DEFAULT 'Media', status TEXT NOT NULL DEFAULT 'Abierta',
          responsible TEXT, created_at TEXT NOT NULL, closed_at TEXT,
          FOREIGN KEY(operation_id) REFERENCES operations(id)
        );
        CREATE TABLE IF NOT EXISTS movements (
          id INTEGER PRIMARY KEY AUTOINCREMENT, item TEXT NOT NULL,
          movement_type TEXT NOT NULL CHECK(movement_type IN ('Entrada','Salida')),
          quantity INTEGER NOT NULL CHECK(quantity > 0), reference TEXT,
          responsible TEXT NOT NULL, notes TEXT, created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS history (
          id INTEGER PRIMARY KEY AUTOINCREMENT, operation_id INTEGER NOT NULL,
          event TEXT NOT NULL, actor TEXT NOT NULL, created_at TEXT NOT NULL,
          FOREIGN KEY(operation_id) REFERENCES operations(id)
        );
        ''')

def now(): return datetime.now().strftime('%Y-%m-%d %H:%M:%S')

def next_code(table, prefix):
    with db() as con:
        row = con.execute(f'SELECT COUNT(*) n FROM {table}').fetchone()
        return f'{prefix}-{row["n"] + 1:04d}'

@app.route('/')
def dashboard():
    with db() as con:
        total = con.execute('SELECT COUNT(*) FROM operations').fetchone()[0]
        open_ops = con.execute("SELECT COUNT(*) FROM operations WHERE status NOT IN ('Finalizada','Cancelada')").fetchone()[0]
        done = con.execute("SELECT COUNT(*) FROM operations WHERE status='Finalizada'").fetchone()[0]
        open_inc = con.execute("SELECT COUNT(*) FROM incidents WHERE status='Abierta'").fetchone()[0]
        recent = con.execute('SELECT * FROM operations ORDER BY updated_at DESC LIMIT 8').fetchall()
        items = con.execute("SELECT item, SUM(CASE WHEN movement_type='Entrada' THEN quantity ELSE -quantity END) stock FROM movements GROUP BY item ORDER BY item").fetchall()
    return render_template('index.html', total=total, open_ops=open_ops, done=done, open_inc=open_inc, recent=recent, items=items)

@app.route('/operations', methods=['GET','POST'])
def operations():
    if request.method == 'POST':
        title=request.form.get('title','').strip(); process=request.form.get('process','').strip(); responsible=request.form.get('responsible','').strip()
        if not title or not process or not responsible:
            flash('Título, proceso y responsable son obligatorios.','error'); return redirect(url_for('operations'))
        code=next_code('operations','OP'); stamp=now()
        with db() as con:
            cur=con.execute('INSERT INTO operations(code,title,process,responsible,status,priority,due_date,description,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?)',
              (code,title,process,responsible,request.form.get('status','Pendiente'),request.form.get('priority','Media'),request.form.get('due_date',''),request.form.get('description',''),stamp,stamp))
            con.execute('INSERT INTO history(operation_id,event,actor,created_at) VALUES(?,?,?,?)',(cur.lastrowid,'Operación creada con estado Pendiente',responsible,stamp))
        flash(f'Operación {code} registrada.','success'); return redirect(url_for('operations'))
    q=request.args.get('q','').strip()
    with db() as con:
        rows=con.execute('SELECT * FROM operations WHERE code LIKE ? OR title LIKE ? OR responsible LIKE ? ORDER BY updated_at DESC', (f'%{q}%',f'%{q}%',f'%{q}%')).fetchall()
    return render_template('operations.html', rows=rows, statuses=STATUSES, priorities=PRIORITIES, q=q)

@app.post('/operations/<int:op_id>/status')
def update_status(op_id):
    status=request.form.get('status','')
    if status not in STATUSES: flash('Estado no válido.','error'); return redirect(url_for('operations'))
    actor=request.form.get('actor','').strip() or 'Usuario de prueba'; stamp=now()
    with db() as con:
        op=con.execute('SELECT status,code FROM operations WHERE id=?',(op_id,)).fetchone()
        if not op: flash('Operación no encontrada.','error'); return redirect(url_for('operations'))
        con.execute('UPDATE operations SET status=?,updated_at=? WHERE id=?',(status,stamp,op_id))
        con.execute('INSERT INTO history(operation_id,event,actor,created_at) VALUES(?,?,?,?)',(op_id,f"Estado cambiado de {op['status']} a {status}",actor,stamp))
    flash(f"Estado de {op['code']} actualizado.",'success'); return redirect(url_for('operations'))

@app.route('/operations/<int:op_id>')
def operation_detail(op_id):
    with db() as con:
        op=con.execute('SELECT * FROM operations WHERE id=?',(op_id,)).fetchone()
        if not op: return 'Operación no encontrada',404
        history=con.execute('SELECT * FROM history WHERE operation_id=? ORDER BY created_at DESC',(op_id,)).fetchall()
        incidents=con.execute('SELECT * FROM incidents WHERE operation_id=? ORDER BY created_at DESC',(op_id,)).fetchall()
    return render_template('detail.html',op=op,history=history,incidents=incidents,statuses=STATUSES)

@app.route('/incidents', methods=['GET','POST'])
def incidents():
    if request.method=='POST':
        title=request.form.get('title','').strip(); detail=request.form.get('detail','').strip()
        if not title or not detail: flash('Título y descripción de la incidencia son obligatorios.','error'); return redirect(url_for('incidents'))
        code=next_code('incidents','INC'); stamp=now(); oid=request.form.get('operation_id') or None
        with db() as con:
            con.execute('INSERT INTO incidents(code,operation_id,title,detail,priority,status,responsible,created_at) VALUES(?,?,?,?,?,?,?,?)',
             (code,oid,title,detail,request.form.get('priority','Media'),'Abierta',request.form.get('responsible','').strip(),stamp))
        flash(f'Incidencia {code} registrada.','success'); return redirect(url_for('incidents'))
    with db() as con:
        rows=con.execute('SELECT i.*,o.code op_code,o.title op_title FROM incidents i LEFT JOIN operations o ON i.operation_id=o.id ORDER BY i.created_at DESC').fetchall()
        ops=con.execute('SELECT id,code,title FROM operations ORDER BY id DESC').fetchall()
    return render_template('incidents.html',rows=rows,ops=ops,priorities=PRIORITIES)

@app.post('/incidents/<int:inc_id>/close')
def close_incident(inc_id):
    with db() as con: con.execute("UPDATE incidents SET status='Cerrada',closed_at=? WHERE id=?",(now(),inc_id))
    flash('Incidencia cerrada.','success'); return redirect(url_for('incidents'))

@app.route('/inventory', methods=['GET','POST'])
def inventory():
    if request.method=='POST':
        item=request.form.get('item','').strip(); typ=request.form.get('movement_type',''); qty=request.form.get('quantity',''); resp=request.form.get('responsible','').strip()
        try: qty=int(qty)
        except: qty=0
        if not item or typ not in ['Entrada','Salida'] or qty<=0 or not resp:
            flash('Verifique artículo, tipo, cantidad positiva y responsable.','error'); return redirect(url_for('inventory'))
        with db() as con:
            current=con.execute("SELECT COALESCE(SUM(CASE WHEN movement_type='Entrada' THEN quantity ELSE -quantity END),0) FROM movements WHERE item=?",(item,)).fetchone()[0]
            if typ=='Salida' and qty>current: flash(f'Saldo insuficiente. Existencia disponible: {current}.','error'); return redirect(url_for('inventory'))
            con.execute('INSERT INTO movements(item,movement_type,quantity,reference,responsible,notes,created_at) VALUES(?,?,?,?,?,?,?)',(item,typ,qty,request.form.get('reference',''),resp,request.form.get('notes',''),now()))
        flash('Movimiento de inventario registrado.','success'); return redirect(url_for('inventory'))
    with db() as con:
        rows=con.execute("SELECT item, SUM(CASE WHEN movement_type='Entrada' THEN quantity ELSE -quantity END) stock FROM movements GROUP BY item ORDER BY item").fetchall()
        movements=con.execute('SELECT * FROM movements ORDER BY created_at DESC LIMIT 30').fetchall()
    return render_template('inventory.html',rows=rows,movements=movements)

@app.route('/reports')
def reports():
    with db() as con:
        by_status=con.execute('SELECT status,COUNT(*) n FROM operations GROUP BY status').fetchall()
        by_priority=con.execute('SELECT priority,COUNT(*) n FROM incidents GROUP BY priority').fetchall()
        recent=con.execute('SELECT code,title,status,responsible,updated_at FROM operations ORDER BY updated_at DESC').fetchall()
    return render_template('reports.html',by_status=by_status,by_priority=by_priority,recent=recent)

@app.route('/export/operations.csv')
def export_operations():
    out=io.StringIO(); w=csv.writer(out); w.writerow(['Código','Título','Proceso','Responsable','Estado','Prioridad','Fecha límite','Creada','Actualizada'])
    with db() as con:
        for r in con.execute('SELECT code,title,process,responsible,status,priority,due_date,created_at,updated_at FROM operations ORDER BY id'):
            w.writerow(list(r))
    return Response('\ufeff'+out.getvalue(),mimetype='text/csv',headers={'Content-Disposition':'attachment; filename=operaciones.csv'})

@app.route('/health')
def health(): return {'status':'ok','app':'Gestión Operativa','timestamp':now()}

init_db()
if __name__=='__main__': app.run(debug=True)
