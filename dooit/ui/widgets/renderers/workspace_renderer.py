from rich.style import Style
from rich.table import Table

from .base_renderer import BaseRenderer, Workspace
from ..inputs.model_inputs import WorkspaceDescription


class WorkspaceRender(BaseRenderer[Workspace]):
    @property
    def model(self) -> Workspace:
        return self._model

    def post_init(self):
        self.description = WorkspaceDescription(self.model)

    def make_renderable(self) -> Table:
        table = super().make_renderable()
        selected = (
            self.tree.highlighted is not None
            and self.tree.get_option_at_index(self.tree.highlighted).id == self.id
        )
        table.rows[-1].style = Style(
            color="#ffffff" if selected else "white",
            bgcolor=self._status_background(selected),
            bold=True if selected else None,
        )
        return table

    def _status_background(self, selected: bool) -> str:
        workspaces = [self.model]
        todos = []
        while workspaces:
            workspace = workspaces.pop()
            workspaces.extend(workspace.workspaces)
            todos.extend(workspace.todos)

        pending = False
        overdue = False
        while todos:
            todo = todos.pop()
            todos.extend(todo.todos)
            pending |= todo.is_pending
            overdue |= todo.is_overdue

        if overdue:
            return "#ad4949" if selected else "#702b2b"
        if pending:
            return "#907217" if selected else "#695514"
        return "#368054" if selected else "#245a39"
