-- W1
SELECT m.membership, COUNT(*), ROUND(SUM(cost), 2)
FROM trips t
JOIN members m ON t.member_id = m.member_id
GROUP BY m.membership
ORDER by count(*) DESC;

-- W2
SELECT count(*), m.first_name, m.last_name
FROM trips t
JOIN members m ON t.member_id = m.member_id
GROUP BY t.member_id
HAVING count(*) > 10;

-- W3
SELECT t.trip_id, t.start_station, m.last_name, t.duration_mins
FROM trips t
JOIN members m ON t.member_id = m.member_id
WHERE duration_mins > 60
ORDER BY duration_mins DESC;

-- W4
SELECT s.name, count(*)
FROM trips t
JOIN stations s ON t.start_station = s.station_id
GROUP BY s.station_id
HAVING t.start_time LIKE '%2026-11-%'
ORDER BY count(*) DESC;

-- W5
SELECT m.last_name as "Name", ROUND(SUM(t.cost), 2) as "Total Cost"
FROM trips t
JOIN members m ON t.member_id = m.member_id
JOIN bikes b ON t.bike_id = b.bike_id
GROUP BY t.member_id
HAVING b.bike_type = 'electric' AND SUM(t.cost) > 50
ORDER BY SUM(t.cost);
