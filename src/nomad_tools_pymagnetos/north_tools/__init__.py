from nomad.config.models.north import NORTHTool
from nomad.config.models.plugins import NorthToolEntryPoint

north_tool_pymagnetos = NORTHTool(
    short_description='Jupyter Notebook server in NOMAD NORTH for NOMAD plugin nomad_tools_pymagnetos.',
    image='ghcr.io/bruyant/nomad_tools_pymagnetos:main',
    description='Jupyter Notebook server in NOMAD NORTH for NOMAD plugin nomad_tools_pymagnetos.',
    external_mounts=[],
    file_extensions=['ipynb'],
    icon='logo/jupyter.svg',
    image_pull_policy='Always',
    default_url='/lab',
    maintainer=[{'email': 'nicolas.bruyant@lncmi.cnrs.fr', 'name': 'Nicolas Bruyant'}],
    mount_path='/home/jovyan',
    path_prefix='lab/tree',
    privileged=False,
    with_path=True,
    display_name='north_tool_pymagnetos',
)

north_entry_point = NorthToolEntryPoint(
    id_url_safe='nomad-tools-pymagnetos-north-tool-pymagnetos',
    north_tool=north_tool_pymagnetos,
)
