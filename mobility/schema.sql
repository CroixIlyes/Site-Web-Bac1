DROP TABLE IF EXISTS airport;
CREATE TABLE airport(iata_code TEXT PRIMARY KEY,
                     name TEXT,
                     latitude_deg REAL,
                     longitude_deg REAL,
                     iso_country TEXT,
                     FOREIGN KEY (iso_country) REFERENCES country(iso_country)
                    );
INSERT INTO airport(iata_code, name, latitude_deg, longitude_deg, iso_country) VALUES("CRL", "Brussels South Charleroi Airport", 50.459202, 4.45382, "BE");
INSERT INTO airport(iata_code, name, latitude_deg, longitude_deg, iso_country) VALUES("CRL", "Brussels South Charleroi Airport", 50.459202, 4.45382, "BE");
DROP TABLE IF EXISTS country;
CREATE TABLE country(iso_country TEXT PRIMARY KEY, name TEXT);
INSERT INTO country(iso_country,name) VALUES("FI", "FINLAND");