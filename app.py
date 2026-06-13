import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# --- CARA AMAN MENENTUKAN FOLDER UPLOAD ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# --- DATA GLOBAL ---
nama_komunitas = "Forum Sahabat Ukhuwah"
slogan = "Belajar, Bertumbuh, dan Bersaudara."
deskripsi = "Wadah persaudaraan bagi para sahabat yang bersama-sama belajar, berdiskusi, dan menguatkan satu sama lain dalam ilmu, iman, dan amal kebaikan."

daftar_pengurus = [
    {"id": 1, "nama": "Dicky", "jabatan": "Ketua Umum", "foto": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=150&h=150&fit=crop"},
    {"id": 2, "nama": "Sahabat Ahmad", "jabatan": "Sekretaris", "foto": "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=150&h=150&fit=crop"},
    {"id": 3, "nama": "Sahabat Sarah", "jabatan": "Bendahara", "foto": "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=150&h=150&fit=crop"}
]

# Sekarang diberikan ID agar bisa dihapus/dikelola secara dinamis
daftar_kegiatan = [
    {"id": 1, "nama": "Kajian Rutin Mingguan", "tanggal": "Setiap Sabtu", "jam": "16.00 WIB"},
    {"id": 2, "nama": "Silaturahmi Akbar FSU", "tanggal": "12 Juli 2026", "jam": "09.00 WIB"},
    {"id": 3, "nama": "Bakti Sosial Komunitas", "tanggal": "25 Agustus 2026", "jam": "08.00 WIB"}
]

daftar_artikel = [
    {"id": 1, "judul": "Pentingnya Menjaga Ukhuwah di Era Digital", "pembicara": "Ustadz Hanan Attaki", "ringkasan": "Ukhuwah adalah pengikat hati yang paling kuat. Di media sosial, mari kita saling menjaga lisan dan jemari kita untuk tetap menguatkan persaudaraan."},
]

daftar_galeri = [
    {"id": 1, "judul": "Kajian Perdana FSU", "foto": "https://images.unsplash.com/photo-1528605248644-14dd04022da1?w=400&h=250&fit=crop"},
    {"id": 2, "judul": "Baksos Ramadhan", "foto": "https://images.unsplash.com/photo-1488521787991-ed7bbaae773c?w=400&h=250&fit=crop"}
]

data_pendaftar = []

# --- ROUTE USER UMUM ---
@app.route('/')
def home():
    return render_template('index.html', nama=nama_komunitas, slogan=slogan, info=deskripsi, 
                           pengurus=daftar_pengurus, artikel=daftar_artikel, galeri=daftar_galeri)

@app.route('/jadwal')
def jadwal():
    return render_template('jadwal.html', kegiatan=daftar_kegiatan)

@app.route('/daftar', methods=['GET', 'POST'])
def daftar():
    if request.method == 'POST':
        pendaftar = {
            "nama": request.form.get('nama_lengkap'),
            "wa": request.form.get('no_wa'),
            "tipe": request.form.get('jenis_daftar'),
            "divisi": request.form.get('divisi_volunteer', '-'),
            "alasan": request.form.get('alasan_gabung')
        }
        data_pendaftar.append(pendaftar)
        return render_template('daftar.html', sukses=True, nama_baru=pendaftar['nama'], tipe=pendaftar['tipe'])
    return render_template('daftar.html', sukses=False)

# --- ROUTE ADMIN PANEL ---
PASSWORD_ADMIN = "fsu123"

@app.route('/admin', methods=['GET', 'POST'])
def admin_panel():
    error = None
    if request.method == 'POST' and 'password' in request.form:
        if request.form.get('password') == PASSWORD_ADMIN:
            return render_template('admin.html', pengurus=daftar_pengurus, pendaftar=data_pendaftar, 
                                   artikel=daftar_artikel, galeri=daftar_galeri, kegiatan=daftar_kegiatan, login=True)
        else:
            error = "Password Salah!"
            return render_template('admin.html', login=False, error=error)
    return render_template('admin.html', login=False, error=error)

# --- AKSI TAMBAH DATA ---
@app.route('/admin/tambah-kegiatan', methods=['POST'])
def tambah_kegiatan():
    baru = {
        "id": len(daftar_kegiatan) + 1,
        "nama": request.form.get('nama'),
        "tanggal": request.form.get('tanggal'),
        "jam": request.form.get('jam')
    }
    daftar_kegiatan.append(baru)
    return redirect(url_for('admin_panel'))

@app.route('/admin/tambah-pengurus', methods=['POST'])
def tambah_pengurus():
    file_foto = request.files.get('foto')
    if file_foto and file_foto.filename != '':
        nama_file = file_foto.filename
        file_foto.save(os.path.join(app.config['UPLOAD_FOLDER'], nama_file))
        url_foto = url_for('static', filename=nama_file)
    else:
        url_foto = "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=150&h=150&fit=crop"
        
    baru = {
        "id": len(daftar_pengurus) + 1,
        "nama": request.form.get('nama'),
        "jabatan": request.form.get('jabatan'),
        "foto": url_foto
    }
    daftar_pengurus.append(baru)
    return redirect(url_for('admin_panel'))

@app.route('/admin/tambah-artikel', methods=['POST'])
def tambah_artikel():
    baru = {
        "id": len(daftar_artikel) + 1,
        "judul": request.form.get('judul'),
        "pembicara": request.form.get('pembicara'),
        "ringkasan": request.form.get('ringkasan')
    }
    daftar_artikel.append(baru)
    return redirect(url_for('admin_panel'))

@app.route('/admin/tambah-galeri', methods=['POST'])
def tambah_galeri():
    file_foto = request.files.get('foto')
    if file_foto and file_foto.filename != '':
        nama_file = file_foto.filename
        file_foto.save(os.path.join(app.config['UPLOAD_FOLDER'], nama_file))
        url_foto = url_for('static', filename=nama_file)
    else:
        url_foto = "https://images.unsplash.com/photo-1511632765486-a01980e01a18?w=400&h=250&fit=crop"

    baru = {
        "id": len(daftar_galeri) + 1,
        "judul": request.form.get('judul'),
        "foto": url_foto
    }
    daftar_galeri.append(baru)
    return redirect(url_for('admin_panel'))

# --- AKSI HAPUS DATA ---
@app.route('/admin/hapus-kegiatan/<int:id_kegiatan>')
def delete_kegiatan(id_kegiatan):
    global daftar_kegiatan
    daftar_kegiatan = [k for k in daftar_kegiatan if k['id'] != id_kegiatan]
    return redirect(url_for('admin_panel'))

@app.route('/admin/hapus-pengurus/<int:id_pengurus>')
def hapus_pengurus(id_pengurus):
    global daftar_pengurus
    daftar_pengurus = [p for p in daftar_pengurus if p['id'] != id_pengurus]
    return redirect(url_for('admin_panel'))

@app.route('/admin/hapus-artikel/<int:id_artikel>')
def hapus_artikel(id_artikel):
    global daftar_artikel
    daftar_artikel = [a for a in daftar_artikel if a['id'] != id_artikel]
    return redirect(url_for('admin_panel'))

@app.route('/admin/hapus-galeri/<int:id_galeri>')
def hapus_galeri(id_galeri):
    global daftar_galeri
    daftar_galeri = [g for g in daftar_galeri if g['id'] != id_galeri]
    return redirect(url_for('admin_panel'))

if __name__ == '__main__':
    app.run(debug=True)