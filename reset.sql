-- Drop everything in reverse dependency order
DROP TABLE IF EXISTS playlist_songs CASCADE;
DROP TABLE IF EXISTS playlists      CASCADE;
DROP TABLE IF EXISTS songs          CASCADE;
DROP TABLE IF EXISTS albums         CASCADE;
DROP TABLE IF EXISTS artists        CASCADE;