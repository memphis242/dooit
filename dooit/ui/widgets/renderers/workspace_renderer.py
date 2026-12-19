from .base_renderer import BaseRenderer, Workspace
from ..inputs.model_inputs import WorkspaceDescription


class WorkspaceRender(BaseRenderer[Workspace]):
    @property
    def model(self) -> Workspace:
        return self._model

    def post_init(self):
        self.description = WorkspaceDescription(self.model)

    def make_renderable(self):
        table = super().make_renderable()
        selected = (
            self.tree.highlighted is not None
            and self.tree.get_option_at_index(self.tree.highlighted).id == self.id
        )
        emphasis = "bold " if selected else ""
        table.rows[-1].style = f"{emphasis}white on {self.status_background}"
        return table

    @property
    def status_background(self) -> str:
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
            return "#702b2b"
        if pending:
            return "#695514"
        return "#245a39"
