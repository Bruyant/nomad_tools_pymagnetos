def test_importing_north_tool():
    # this will raise an exception if pydantic model validation fails
    from nomad_tools_pymagnetos.north_tools import north_entry_point

    expected_id = 'nomad-tools-pymagnetos-north-tool-pymagnetos'
    assert (
        north_entry_point.id_url_safe == expected_id
        or north_entry_point.id == 'nomad-north-nomad_tools_pymagnetos'
    ), 'NORTHTool entry point has incorrect id or id_url_safe'
