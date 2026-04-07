from services.mysql_service import MySQLService


def main():
    mysql = MySQLService()

    # Test simple : on regarde les 5 premières lignes de wp_posts
    sql = "SELECT ID, post_title, post_type FROM wp_posts LIMIT 5;"
    result = mysql.query(sql)
    print(result)


if __name__ == "__main__":
    main()
