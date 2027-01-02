from geoalchemy2 import Geography
from sqlalchemy import Column, MetaData, String, Table, func, insert, select

WGS_84 = 4326


def test_search_points_within_radius_in_metres(database):
    places = Table(
        "temporary_places",
        MetaData(),
        Column("name", String, primary_key=True),
        Column("location", Geography("POINT", srid=WGS_84), nullable=False),
        prefixes=["TEMPORARY"],
    )
    # Points are written as longitude, then latitude. At this latitude
    # 0.01 degrees are about 830 m to the east, but 1110 m to the north.
    # This also proves that the two coordinates are not swapped.
    centre = "SRID=4326;POINT(23.58 42.18)"
    rows = [
        {"name": "centre", "location": centre},
        {"name": "east", "location": "SRID=4326;POINT(23.59 42.18)"},
        {"name": "north", "location": "SRID=4326;POINT(23.58 42.19)"},
    ]

    def find_names(connection, radius_in_metres):
        is_near = func.ST_DWithin(
            places.c.location, func.ST_GeogFromText(centre), radius_in_metres
        )
        query = select(places.c.name).where(is_near).order_by(places.c.name)
        return connection.scalars(query).all()

    with database.begin() as connection:
        places.create(connection)
        connection.execute(insert(places), rows)

        assert find_names(connection, 800) == ["centre"]
        assert find_names(connection, 1000) == ["centre", "east"]
        assert find_names(connection, 1200) == ["centre", "east", "north"]
