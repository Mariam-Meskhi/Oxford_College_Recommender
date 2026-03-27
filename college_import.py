import sqlite3

# Connect to SQLite database (or create if it doesn't exist)
con = sqlite3.connect("colleges.db")
cur = con.cursor()

# Drop table if it already exists
cur.execute("DROP TABLE IF EXISTS colleges")

# Create table
cur.execute("""
CREATE TABLE colleges (
    id INTEGER PRIMARY KEY,
    name TEXT,
    college_age INTEGER,
    close_to_centre INTEGER,
    postgraduate_students_size INTEGER,
    undergraduate_students_size INTEGER,
    pint_price INTEGER,
    postgraduates_acommodation_guarantee INTEGER,
    formal_dinner_frequency INTEGER,
    dining_hall_impressiveness INTEGER,
    library_impressiveness INTEGER,
    sports_strength INTEGER,
    accommodation_cost INTEGER
)
""")

# Insert all 39 colleges (1–10 ranked values)
cur.executescript("""
INSERT INTO colleges VALUES
(1,'Balliol College',10,9,8,6,7,6,7,8,9,8,7),
(2,'Brasenose College',7,10,4,6,1,4,8,7,7,7,6),
(3,'Christ Church',6,10,4,9,6,6,9,10,9,9,6),
(4,'Corpus Christi College',6,9,1,4,6,3,6,7,7,6,9),
(5,'Exeter College',9,10,3,5,3,5,7,6,6,6,6),
(6,'Green Templeton College',1,7,9,3,6,2,3,4,6,5,6),
(7,'Harris Manchester College',4,8,2,3,7,5,4,4,5,4,2),
(8,'Hertford College',9,9,6,7,5,4,7,6,7,6,7),
(9,'Jesus College',6,10,6,5,4,6,7,6,6,6,2),
(10,'Keble College',3,7,9,10,3,9,8,7,6,7,6),
(11,'Kellogg College',1,5,10,1,7,2,3,4,5,4,6),
(12,'Lady Margaret Hall',3,4,7,7,7,4,6,6,7,6,7),
(13,'Linacre College',2,6,9,1,7,2,3,4,6,5,8),
(14,'Lincoln College',7,10,7,4,4,7,7,6,7,6,7),
(15,'Magdalen College',7,8,2,7,4,7,9,9,9,8,9),
(16,'Mansfield College',3,7,3,3,1,4,5,5,6,6,3),
(17,'Merton College',10,9,4,4,3,4,8,8,8,7,7),
(18,'New College',8,8,7,8,3,4,9,9,9,8,7),
(19,'Nuffield College',2,9,1,1,7,3,4,5,7,5,6),
(20,'Oriel College',9,9,5,5,1,8,8,7,7,7,3),
(21,'Pembroke College',6,10,5,6,1,4,7,6,7,6,3),
(22,'The Queen''s College',9,9,2,6,6,4,9,9,7,8,7),
(23,'Regent''s Park College',2,8,1,3,8,5,6,6,6,6,7),
(24,'Reuben College',1,7,7,1,7,2,2,3,5,4,5),
(25,'St Anne''s College',3,6,8,10,3,4,5,5,6,6,9),
(26,'St Antony''s College',2,5,9,1,7,2,3,4,7,5,7),
(27,'St Catherine''s College',2,5,8,10,8,4,6,6,6,6,8),
(28,'St Cross College',2,9,10,1,7,2,2,3,5,4,1),
(29,'St Edmund Hall',10,9,6,6,7,5,8,7,7,7,8),
(30,'St Hilda''s College',2,6,4,7,10,3,6,6,6,6,3),
(31,'St Hugh''s College',3,4,8,8,4,3,6,6,7,6,6),
(32,'St John''s College',6,9,5,7,4,6,9,9,9,8,6),
(33,'St Peter''s College',2,10,5,5,6,7,6,6,6,6,6),
(34,'Somerville College',3,7,6,9,3,8,6,6,6,6,7),
(35,'Trinity College',6,8,2,4,6,5,8,8,8,7,10),
(36,'University College',10,9,5,7,7,5,8,8,8,7,8),
(37,'Wadham College',6,8,3,9,7,6,7,7,7,7,7),
(38,'Wolfson College',2,1,10,1,1,7,4,5,6,5,3),
(39,'Worcester College',5,8,3,8,7,4,8,8,8,7,6);
""")

# Commit changes
con.commit()

# Test insertion
print("Number of colleges inserted:",
      cur.execute("SELECT COUNT(*) FROM colleges").fetchone()[0])

# Close connection
con.close()
