from sample_data import (
    build_initiative_table,
    build_process_map_rows,
    build_solution_register,
)


def test_build_initiative_table_has_expected_columns():
    initiatives = build_initiative_table()

    assert {"initiative", "process_stage", "owner", "privacy_risk", "platform"} <= set(initiatives.columns)
    assert len(initiatives) >= 6


def test_build_process_map_rows_returns_current_and_future_states():
    initiatives = build_initiative_table()
    process_rows = build_process_map_rows(initiatives)

    assert {"initiative", "as_is", "to_be", "data_flow"} <= set(process_rows.columns)
    assert len(process_rows) == len(initiatives)


def test_build_solution_register_summarises_platforms_and_controls():
    initiatives = build_initiative_table()
    register = build_solution_register(initiatives)

    assert {"platform", "initiative_count", "privacy_control"} <= set(register.columns)
    assert len(register) >= 3
