DROP TABLE IF EXISTS members;
DROP TABLE IF EXISTS expeditions;
DROP TABLE IF EXISTS peaks;
DROP TABLE IF EXISTS injury_types;
DROP TABLE IF EXISTS seasons;
DROP TABLE IF EXISTS status;
DROP TABLE IF EXISTS countries;
DROP TABLE IF EXISTS peak_comments;
DROP TABLE IF EXISTS member_comments;

CREATE TABLE seasons (
    season_id INTEGER PRIMARY KEY,
    name TEXT
);

INSERT INTO seasons (season_id, name) VALUES
(1, 'Spring'),
(2, 'Summer'),
(3, 'Autumn'),
(4, 'Winter');

CREATE TABLE status (
    status_code TEXT PRIMARY KEY,
    description TEXT
);

INSERT INTO status (status_code, description) VALUES
('HA', 'H-A Worker'),
('CL', 'Climber'),
('LD', 'Leader'),
('SR', 'Sirdar');

DROP TABLE IF EXISTS countries;

CREATE TABLE countries (
    country_code TEXT PRIMARY KEY,
    country_name TEXT
);
INSERT INTO countries (country_code, country_name) VALUES
('AF', 'Afghanistan'),
('AL', 'Albania'),
('DZ', 'Algeria'),
('AD', 'Andorra'),
('AO', 'Angola'),
('AG', 'Antigua and Barbuda'),
('AR', 'Argentina'),
('AM', 'Armenia'),
('AU', 'Australia'),
('AT', 'Austria'),
('AZ', 'Azerbaijan'),
('BS', 'Bahamas'),
('BH', 'Bahrain'),
('BD', 'Bangladesh'),
('BB', 'Barbados'),
('BY', 'Belarus'),
('BE', 'Belgium'),
('BZ', 'Belize'),
('BJ', 'Benin'),
('BT', 'Bhutan'),
('BO', 'Bolivia'),
('BA', 'Bosnia and Herzegovina'),
('BW', 'Botswana'),
('BR', 'Brazil'),
('BN', 'Brunei'),
('BG', 'Bulgaria'),
('BF', 'Burkina Faso'),
('BI', 'Burundi'),
('CV', 'Cabo Verde'),
('KH', 'Cambodia'),
('CM', 'Cameroon'),
('CA', 'Canada'),
('CF', 'Central African Republic'),
('TD', 'Chad'),
('CL', 'Chile'),
('CN', 'China'),
('CO', 'Colombia'),
('KM', 'Comoros'),
('CD', 'Congo (Democratic Republic)'),
('CG', 'Congo (Republic)'),
('CR', 'Costa Rica'),
('CI', "Côte d'Ivoire"),
('HR', 'Croatia'),
('CU', 'Cuba'),
('CY', 'Cyprus'),
('CZ', 'Czech Republic'),
('DK', 'Denmark'),
('DJ', 'Djibouti'),
('DM', 'Dominica'),
('DO', 'Dominican Republic'),
('EC', 'Ecuador'),
('EG', 'Egypt'),
('SV', 'El Salvador'),
('GQ', 'Equatorial Guinea'),
('ER', 'Eritrea'),
('EE', 'Estonia'),
('SZ', 'Eswatini'),
('ET', 'Ethiopia'),
('FJ', 'Fiji'),
('FI', 'Finland'),
('FR', 'France'),
('GA', 'Gabon'),
('GM', 'Gambia'),
('GE', 'Georgia'),
('DE', 'Germany'),
('GH', 'Ghana'),
('GR', 'Greece'),
('GD', 'Grenada'),
('GT', 'Guatemala'),
('GN', 'Guinea'),
('GW', 'Guinea-Bissau'),
('GY', 'Guyana'),
('HT', 'Haiti'),
('HN', 'Honduras'),
('HU', 'Hungary'),
('IS', 'Iceland'),
('IN', 'India'),
('ID', 'Indonesia'),
('IR', 'Iran'),
('IQ', 'Iraq'),
('IE', 'Ireland'),
('IL', 'Israel'),
('IT', 'Italy'),
('JM', 'Jamaica'),
('JP', 'Japan'),
('JO', 'Jordan'),
('KZ', 'Kazakhstan'),
('KE', 'Kenya'),
('KI', 'Kiribati'),
('KP', 'North Korea'),
('KR', 'South Korea'),
('KW', 'Kuwait'),
('KG', 'Kyrgyzstan'),
('LA', 'Laos'),
('LV', 'Latvia'),
('LB', 'Lebanon'),
('LS', 'Lesotho'),
('LR', 'Liberia'),
('LY', 'Libya'),
('LI', 'Liechtenstein'),
('LT', 'Lithuania'),
('LU', 'Luxembourg'),
('MG', 'Madagascar'),
('MW', 'Malawi'),
('MY', 'Malaysia'),
('MV', 'Maldives'),
('ML', 'Mali'),
('MT', 'Malta'),
('MH', 'Marshall Islands'),
('MR', 'Mauritania'),
('MU', 'Mauritius'),
('MX', 'Mexico'),
('FM', 'Micronesia'),
('MD', 'Moldova'),
('MC', 'Monaco'),
('MN', 'Mongolia'),
('ME', 'Montenegro'),
('MA', 'Morocco'),
('MZ', 'Mozambique'),
('MM', 'Myanmar'),
('NA', 'Namibia'),
('NR', 'Nauru'),
('NP', 'Nepal'),
('NL', 'Netherlands'),
('NZ', 'New Zealand'),
('NI', 'Nicaragua'),
('NE', 'Niger'),
('NG', 'Nigeria'),
('MK', 'North Macedonia'),
('NO', 'Norway'),
('OM', 'Oman'),
('PK', 'Pakistan'),
('PW', 'Palau'),
('PA', 'Panama'),
('PG', 'Papua New Guinea'),
('PY', 'Paraguay'),
('PE', 'Peru'),
('PH', 'Philippines'),
('PL', 'Poland'),
('PT', 'Portugal'),
('QA', 'Qatar'),
('RO', 'Romania'),
('RU', 'Russia'),
('RW', 'Rwanda'),
('KN', 'Saint Kitts and Nevis'),
('LC', 'Saint Lucia'),
('VC', 'Saint Vincent and the Grenadines'),
('WS', 'Samoa'),
('SM', 'San Marino'),
('ST', 'Sao Tome and Principe'),
('SA', 'Saudi Arabia'),
('SN', 'Senegal'),
('RS', 'Serbia'),
('SC', 'Seychelles'),
('SL', 'Sierra Leone'),
('SG', 'Singapore'),
('SK', 'Slovakia'),
('SI', 'Slovenia'),
('SB', 'Solomon Islands'),
('SO', 'Somalia'),
('ZA', 'South Africa'),
('SS', 'South Sudan'),
('ES', 'Spain'),
('LK', 'Sri Lanka'),
('SD', 'Sudan'),
('SR', 'Suriname'),
('SE', 'Sweden'),
('CH', 'Switzerland'),
('SY', 'Syria'),
('TW', 'Taiwan'),
('TJ', 'Tajikistan'),
('TZ', 'Tanzania'),
('TH', 'Thailand'),
('TL', 'Timor-Leste'),
('TG', 'Togo'),
('TO', 'Tonga'),
('TT', 'Trinidad and Tobago'),
('TN', 'Tunisia'),
('TR', 'Turkey'),
('TM', 'Turkmenistan'),
('TV', 'Tuvalu'),
('UG', 'Uganda'),
('UA', 'Ukraine'),
('AE', 'United Arab Emirates'),
('GB', 'United Kingdom'),
('US', 'United States'),
('UY', 'Uruguay'),
('UZ', 'Uzbekistan'),
('VU', 'Vanuatu'),
('VA', 'Vatican City'),
('VE', 'Venezuela'),
('VN', 'Vietnam'),
('YE', 'Yemen'),
('ZM', 'Zambia'),
('ZW', 'Zimbabwe');

CREATE TABLE peaks (
    peakid TEXT PRIMARY KEY,
    name TEXT,
    height INTEGER
);

INSERT INTO peaks (peakid, name, height) VALUES
('EVER', 'Everest', 8848),
('K2', 'K2', 8611),
('MAKA', 'Makalu', 8481),
('CHOY', 'Cho Oyu', 8188),
('AMAD', 'Ama Dablam', 6812);

CREATE TABLE expeditions (
    expid TEXT PRIMARY KEY,
    peakid TEXT,
    year INTEGER,
    season INTEGER,
    FOREIGN KEY (peakid) REFERENCES peaks(peakid),
    FOREIGN KEY (season) REFERENCES seasons(season_id)
);

INSERT INTO expeditions (expid, peakid, year, season) VALUES
('EVER10180', 'EVER', 2010, 1),
('K2202201', 'K2', 2022, 2),
('MAKA1901', 'MAKA', 2019, 1),
('CHOY2015', 'CHOY', 2015, 3),
('AMAD2230', 'AMAD', 2022, 3);

CREATE TABLE injury_types (
    type_id INTEGER PRIMARY KEY,
    description TEXT
);

INSERT INTO injury_types (type_id, description) VALUES
(0, 'None'),
(1, 'Frostbite'),
(2, 'Fall'),
(3, 'Illness'),
(4, 'Avalanche');

DROP TABLE IF EXISTS members;
CREATE TABLE members (
    membid       INTEGER PRIMARY KEY AUTOINCREMENT,
    expid        VARCHAR(15),
    fname        VARCHAR(50),
    lname        VARCHAR(50),
    sex          CHAR(1),
    injurytype   INTEGER,
    citizen      VARCHAR(5),
    status_code  VARCHAR(10),
    image        TEXT,
    FOREIGN KEY (expid)       REFERENCES expeditions(expid) ON DELETE CASCADE,
    FOREIGN KEY (injurytype)  REFERENCES injury_types(type_id),
    FOREIGN KEY (citizen)     REFERENCES countries(country_code),
    FOREIGN KEY (status_code) REFERENCES status(status_code)
);

INSERT INTO members (membid, expid, fname, lname, sex, injurytype, citizen, status_code) VALUES
(1, 'EVER10180', 'Dawa', 'Sherpa', 'M', 0, 'NP', 'HA'),
(2, 'K2202201', 'Airi', 'Watanabe', 'F', 1, 'JP', 'CL'),
(3, 'MAKA1901', 'Bernard', 'Lagarrigue', 'M', 0, 'FR', 'CL'),
(4, 'CHOY2015', 'John', 'Doe', 'M', 2, 'US', 'CL'),
(5, 'AMAD2230', 'Jane', 'Smith', 'F', 0, 'GB', 'LD');

CREATE TABLE member_comments (
    comment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    member_id INTEGER NOT NULL,
    parent_comment_id INTEGER,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (member_id) REFERENCES members (membid) ON DELETE CASCADE,
    FOREIGN KEY (parent_comment_id) REFERENCES member_comments (comment_id) ON DELETE CASCADE
);

CREATE TABLE peak_comments (
    comment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    peak_id TEXT NOT NULL,
    parent_comment_id INTEGER,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (peak_id) REFERENCES peaks (peakid) ON DELETE CASCADE,
    FOREIGN KEY (parent_comment_id) REFERENCES peak_comments (comment_id) ON DELETE CASCADE
);

SELECT m.membid, m.expid, e.peakid
FROM members m
LEFT JOIN expeditions e ON m.expid = e.expid
WHERE e.peakid IS NULL;
