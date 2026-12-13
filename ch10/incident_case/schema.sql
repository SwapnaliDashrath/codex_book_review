-- Reviewer's stand-in for the incident case (not from the chapter).
-- backend_owner = the "single powerful key": it owns the table.
-- app_backend   = the role the fixed backend uses for user requests.
DROP TABLE IF EXISTS videos;
DROP ROLE IF EXISTS backend_owner; DROP ROLE IF EXISTS app_backend;
CREATE ROLE backend_owner LOGIN;
CREATE ROLE app_backend LOGIN;
CREATE TABLE videos (id int PRIMARY KEY, owner_id text NOT NULL, title text NOT NULL);
ALTER TABLE videos OWNER TO backend_owner;
INSERT INTO videos VALUES (1,'alice','Alice demo'),(2,'alice','Alice launch'),(3,'bob','Bob private cut');
GRANT SELECT, INSERT, UPDATE, DELETE ON videos TO app_backend;
