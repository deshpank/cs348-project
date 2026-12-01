-- CS348 Project Music Library - Database Schema

-- Artists table
CREATE TABLE IF NOT EXISTS artists (
    artist_id   SERIAL PRIMARY KEY,
    name        VARCHAR(255) NOT NULL,
    genre       VARCHAR(100),
    country     VARCHAR(100),
    followers   NUMERIC(5,1) -- spotify followers in millions
);

-- Albums table
CREATE TABLE IF NOT EXISTS albums (
    album_id    SERIAL PRIMARY KEY,
    title       VARCHAR(255) NOT NULL,
    artist_id   INT NOT NULL REFERENCES artists(artist_id) ON DELETE CASCADE,
    release_year INT,
    label       VARCHAR(255)
);

-- Songs table
CREATE TABLE IF NOT EXISTS songs (
    song_id      SERIAL PRIMARY KEY,
    title        VARCHAR(255) NOT NULL,
    album_id     INT REFERENCES albums(album_id) ON DELETE SET NULL,
    artist_id    INT NOT NULL REFERENCES artists(artist_id) ON DELETE CASCADE,
    duration_sec INT
);

-- Playlists table
CREATE TABLE IF NOT EXISTS playlists (
    playlist_id SERIAL PRIMARY KEY,
    name        VARCHAR(255) NOT NULL,
    description TEXT,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Playlist_Songs (junction table)
CREATE TABLE IF NOT EXISTS playlist_songs (
    playlist_id INT NOT NULL REFERENCES playlists(playlist_id) ON DELETE CASCADE,
    song_id     INT NOT NULL REFERENCES songs(song_id) ON DELETE CASCADE,
    position    INT NOT NULL,
    PRIMARY KEY (playlist_id, song_id)
);

-- ============================================================
-- Indexes
-- ============================================================
CREATE INDEX IF NOT EXISTS idx_songs_artist   ON songs(artist_id);
CREATE INDEX IF NOT EXISTS idx_songs_album    ON songs(album_id);
CREATE INDEX IF NOT EXISTS idx_albums_artist  ON albums(artist_id);
CREATE INDEX IF NOT EXISTS idx_songs_title    ON songs(title);
CREATE INDEX IF NOT EXISTS idx_artists_name   ON artists(name);
CREATE INDEX IF NOT EXISTS idx_playlist_songs ON playlist_songs(playlist_id);

-- ============================================================
-- Artists
-- artist_id 1: Billie Eilish
-- artist_id 2: Arijit Singh
-- artist_id 3: The Neighbourhood
-- artist_id 4: Sombr
-- artist_id 5: Sofiane Pamart
-- artist_id 6: Olivia Rodrigo
-- ============================================================
INSERT INTO artists (name, genre, country, followers) VALUES
    ('Billie Eilish',     'Pop',       'USA',    80.5),
    ('Arijit Singh',      'Bollywood', 'India',  53.5),
    ('The Neighbourhood', 'Rock',      'USA',    51.9),
    ('Sombr',             'Pop',       'USA',    54.7),
    ('Sofiane Pamart',    'Classical', 'France',  2.2),
    ('Olivia Rodrigo',    'Pop',       'USA',    72.6)
ON CONFLICT DO NOTHING;

-- ============================================================
-- Albums
-- Billie Eilish     → album_id  1, 2, 3
-- Arijit Singh      → album_id  4, 5
-- The Neighbourhood → album_id  6, 7
-- Sombr             → album_id  8
-- Sofiane Pamart    → album_id  9, 10
-- Olivia Rodrigo    → album_id 11, 12, 13
-- ============================================================
INSERT INTO albums (title, artist_id, release_year, label) VALUES
    ('HIT ME HARD AND SOFT',                      1, 2024, 'Darkroom Records'),
    ('Happier Than Ever',                          1, 2021, 'Darkroom Records'),
    ('When We All Fall Asleep, Where Do We Go?',  1, 2019, 'Darkroom Records'),
    ('Love Dose',                                  2, 2016, 'Oriyon Music'),
    ('Kedarnath',                                  2, 2018, 'Sony Music India'),
    ('I Love You.',                                3, 2013, 'Columbia Records'),
    ('Wiped Out!',                                 3, 2015, 'Columbia Records'),
    ('I Barely Know Her',                         4, 2025, 'Interscope Records'),
    ('PLANET GOLD',                                  5, 2021, 'Universal Music'),
    ('Lettre a la Pleiade',                        5, 2023, 'Universal Music'),
    ('SOUR',                                       6, 2021, 'Geffen Records'),
    ('GUTS',                                       6, 2023, 'Geffen Records'),
    ('you seem pretty sad for a girl so in love',    6, 2026, 'Geffen Records')
ON CONFLICT DO NOTHING;

-- ============================================================
-- Songs  (no play_count column)
-- Billie Eilish     → song_id  1–13
-- Arijit Singh      → song_id 14–19
-- The Neighbourhood → song_id 20–25
-- Sombr             → song_id 26–29
-- Sofiane Pamart    → song_id 30–36
-- Olivia Rodrigo    → song_id 37–49
-- ============================================================
INSERT INTO songs (title, album_id, artist_id, duration_sec) VALUES
    -- Billie Eilish – HIT ME HARD AND SOFT (album 1)
    ('LUNCH',                  1, 1, 175),  -- song 1
    ('BIRDS OF A FEATHER',     1, 1, 210),  -- song 2
    ('WILDFLOWER',             1, 1, 257),  -- song 3
    ('THE GREATEST',           1, 1, 232),  -- song 4
    ('L''AMOUR DE MA VIE',     1, 1, 296),  -- song 5

    -- Billie Eilish – Happier Than Ever (album 2)
    ('Happier Than Ever',      2, 1, 295),  -- song 6
    ('Therefore I Am',         2, 1, 174),  -- song 7
    ('NDA',                    2, 1, 211),  -- song 8
    ('Oxytocin',               2, 1, 214),  -- song 9

    -- Billie Eilish – When We All Fall Asleep (album 3)
    ('bad guy',                3, 1, 194),  -- song 10
    ('bury a friend',          3, 1, 193),  -- song 11
    ('wish you were gay',      3, 1, 201),  -- song 12
    ('when the party''s over', 3, 1, 196),  -- song 13

    -- Arijit Singh – Love Dose (album 4)
    ('Love Dose',              4, 2, 238),  -- song 14
    ('Zaalima',               4, 2, 299),  -- song 15
    ('Tum Hi Ho',              4, 2, 261),  -- song 16

    -- Arijit Singh – Kedarnath (album 5)
    ('Namo Namo',              5, 2, 296),  -- song 17
    ('Jee Lein',               5, 2, 268),  -- song 18
    ('Qaafirana',              5, 2, 317),  -- song 19

    -- The Neighbourhood – I Love You. (album 6)
    ('Sweater Weather',        6, 3, 242),  -- song 20
    ('Afraid',                 6, 3, 196),  -- song 21
    ('A Little Death',         6, 3, 251),  -- song 22

    -- The Neighbourhood – Wiped Out! (album 7)
    ('Single',                 7, 3, 262),  -- song 23
    ('Daddy Issues',           7, 3, 260),  -- song 24
    ('Cry Baby',               7, 3, 193),  -- song 25

    -- Sombr – I Barely Knew Her (album 8)
    ('back to friends',        8, 4, 199),  -- song 26
    ('crushing',               8, 4, 197),  -- song 27
    ('12 to 12',               8, 4, 242),  -- song 28
    ('come closer',            8, 4, 194),  -- song 29

    -- Sofiane Pamart – PLANET GOLD (album 9)
    ('Alaska',                 9, 5, 239),  -- song 30
    ('Medellin',               9, 5, 374),  -- song 31
    ('London',                  9, 5, 157),  -- song 32
    ('Ocean',                   9, 5, 132),  -- song 33

    -- Sofiane Pamart – Lettre à la Pléiade (album 10)
    ('Lettre a la Pleiade',   10, 5, 231),  -- song 34
    ('Aube',                  10, 5, 189),  -- song 35
    ('Crepuscule',            10, 5, 217),  -- song 36

    -- Olivia Rodrigo – SOUR (album 11)
    ('brutal',                11, 6, 132),  -- song 37
    ('traitor',               11, 6, 231),  -- song 38
    ('drivers license',       11, 6, 242),  -- song 39
    ('deja vu',               11, 6, 215),  -- song 40
    ('good 4 u',              11, 6, 178),  -- song 41

    -- Olivia Rodrigo – GUTS (album 12)
    ('vampire',               12, 6, 219),  -- song 42
    ('bad idea right?',       12, 6, 175),  -- song 43
    ('get him back!',         12, 6, 193),  -- song 44
    ('lacy',                  12, 6, 211),  -- song 45

    -- Olivia Rodrigo – you seem pretty sad for a girl so in love (album 13)
    ('honeybee',              13, 6, 223),  -- song 46
    ('begged',                13, 6, 217),  -- song 47
    ('less',                  13, 6, 193),  -- song 48
    ('stupid song',           13, 6, 209)   -- song 49
ON CONFLICT DO NOTHING;

-- ============================================================
-- Playlists
-- ============================================================
INSERT INTO playlists (name, description) VALUES
    ('Liked Songs',  'All-time favorite tracks'),
    ('Chill Vibes',  'Relaxing music'),
    ('Workout Mix',  'High energy songs')
ON CONFLICT DO NOTHING;

INSERT INTO playlist_songs (playlist_id, song_id, position) VALUES
    -- Liked Songs
    (1,  2, 1),   -- BIRDS OF A FEATHER
    (1,  6, 2),   -- Happier Than Ever
    (1, 10, 3),   -- bad guy
    (1, 16, 4),   -- Tum Hi Ho
    (1, 20, 5),   -- Sweater Weather
    (1, 39, 6),   -- drivers license
    -- Chill Vibes
    (2,  5, 1),   -- L'AMOUR DE MA VIE
    (2, 13, 2),   -- when the party's over
    (2, 19, 3),   -- Qaafirana
    (2, 31, 4),   -- Medellin
    (2, 38, 5),   -- traitor
    -- Workout Mix
    (3,  7, 1),   -- Therefore I Am
    (3, 11, 2),   -- bury a friend
    (3, 41, 3),   -- good 4 u
    (3, 42, 4),   -- vampire
    (3, 37, 5)    -- brutal
ON CONFLICT DO NOTHING;