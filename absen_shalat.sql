CREATE table guru(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama_guru TEXT NOT NULL,
    email TEXT UNIQUE
    
);

CREATE TABLE kelas  (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama_kelas TEXT NOT NULL,
    id_guru INTEGER,
    FOREIGN KEY (id_guru) REFERENCES guru(id)
);

CREATE TABLE wali(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama_wali TEXT NOT NULL,
    email TEXT UNIQUE
);

CREATE TABLE siswa ( 
    id  INTEGER PRIMARY KEY AUTOINCREMENT,
    nisn TEXT NOT NULL,
    nama_siswa TEXT NOT NULL,
    id_wali INTEGER,
    id_kelas INTEGER,
    FOREIGN KEY (id_wali) REFERENCES wali(id),
    FOREIGN KEY (id_kelas) REFERENCES kelas(id)
);

CREATE TABLE tempat(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama_tempat TEXT NOT NULL
);

CREATE TABLE mengabsen (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_siswa INT,
    tanggal DATE,
    status_absen TEXT,
    id_tempat INTEGER,
    nilai INTEGER,
    FOREIGN KEY (id_siswa) REFERENCES siswa(id),
    FOREIGN KEY (id_tempat)REFERENCES tempat(id)
);