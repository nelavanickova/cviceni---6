from circles_stats import radius_sum


def test_radius_sum_basic():
    assert radius_sum(2, 3) == 5

from circles_stats import has_intersection


def test_has_intersection_basic():
    circle_1 = {"x": 0, "y": 0, "r": 2}
    circle_2 = {"x": 0, "y": 3, "r": 1}

    result = has_intersection(circle_1, circle_2)

    assert result["intersects"] is True
    assert result["intersections_count"] == 1