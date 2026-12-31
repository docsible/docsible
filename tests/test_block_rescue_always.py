"""Tasks in rescue and always sections must appear in table and graph."""

from docsible.utils.mermaid import process_tasks
from docsible.utils.special_tasks_keys import process_special_task_keys


def _task(name):
    return {'name': name, 'ansible.builtin.debug': {'msg': name}}


BLOCK = {
    'name': 'Do the work',
    'block': [_task('Task in block')],
    'rescue': [_task('Task in rescue')],
    'always': [_task('Task in always')],
}


def test_table_lists_all_sections():
    rows = process_special_task_keys(BLOCK)

    assert [(row['name'], row['type']) for row in rows] == [
        ('Do the work', 'block'),
        ('Task in block', 'block'),
        ('Task in rescue', 'rescue'),
        ('Task in always', 'always'),
    ]


def test_graph_draws_always_after_rescue():
    _, graph = process_tasks([BLOCK], 'start', '')

    assert graph.index('task in rescue') < graph.index('|Always Start|') < graph.index('task in always')
    assert '|End of Always Block|' in graph
