SELECT name FROM sqlite_master WHERE type='table';

SELECT m.name, m.restaurant_id FROM menu_items m LEFT JOIN order_items o ON m.item_id = o.item_id WHERE order_id IS NULL;
