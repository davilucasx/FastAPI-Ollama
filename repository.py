from database import get_connection


def get_all_products(limit: int = 10):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, name, description, price, stock
                FROM products
                LIMIT %s;
                """,
                (limit,)
            )

            products = cursor.fetchall()

            return [
                {
                    "id": product[0],
                    "name": product[1],
                    "description": product[2],
                    "price": product[3],
                    "stock": product[4]
                }
                for product in products
            ]

def create_product(product):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO products (name, description, price, stock)
                VALUES (%s, %s, %s, %s)
                RETURNING id, name, description, price, stock;
                """,
                (
                    product.name,
                    product.description,
                    product.price,
                    product.stock
                )
            )

            new_product = cursor.fetchone()

            return {
                "id": new_product[0],
                "name": new_product[1],
                "description": new_product[2],
                "price": new_product[3],
                "stock": new_product[4]
            }

def get_product(product_id: int):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, name, description, price, stock
                FROM products
                WHERE id = %s;
                """,
                (product_id,)
            )

            product = cursor.fetchone()

            if product is None:
                return None

            return {
                "id": product[0],
                "name": product[1],
                "description": product[2],
                "price": product[3],
                "stock": product[4]
            }

def delete_product(product_id: int):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                DELETE FROM products
                WHERE id = %s
                RETURNING id, name, description, price, stock;
                """,
                (product_id,)
            )

            product = cursor.fetchone()

            if product is None:
                return None

            return {
                "id": product[0],
                "name": product[1],
                "description": product[2],
                "price": product[3],
                "stock": product[4]
            }

def update_product(product_id: int, product):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE products
                SET name = %s,
                    description = %s,
                    price = %s,
                    stock = %s
                WHERE id = %s
                RETURNING id, name, description, price, stock;
                """,
                (
                    product.name,
                    product.description,
                    product.price,
                    product.stock,
                    product_id
                )
            )

            updated_product = cursor.fetchone()

            if updated_product is None:
                return None

            return {
                "id": updated_product[0],
                "name": updated_product[1],
                "description": updated_product[2],
                "price": updated_product[3],
                "stock": updated_product[4]
            }