--perintah ini akan membuat tabel 'guru'

    CREATE TABLE guru (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama_guru TEXT,
        nip TEXT UNIQUE,
        alamat TEXT , 
        no_hp TEXT
    );
--perintah ini akan membuat tabel 'kelas' 

    CREATE TABLE kelas (
    id_kelas INTEGER PRIMARY KEY AUTOINCREMENT,
    nama_kelas TEXT NOT NULL,
    id_guru INTEGER,
    FOREIGN KEY (id_kelas) REFERENCES guru(id)
);
--perintah ini akan membuat tabel 'siswa' 


    CREATE TABLE siswa (
    id INTEGER PRIMARY KEY AUTOINCREMENT ,
    nama TEXT NOT NULL,
    nisn TEXT UNIQUE,
    alamat TEXT,
    no_hp TEXT, 
    id_kelas INTEGER,
    FOREIGN KEY (id_kelas) REFERENCES kelas(id)
); 
