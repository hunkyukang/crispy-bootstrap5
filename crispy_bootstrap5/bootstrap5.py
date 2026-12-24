from copy import copy

from crispy_forms.bootstrap import Accordion
from crispy_forms.layout import Field


class FloatingField(Field):
    template = "bootstrap5/layout/floating_field.html"

    def __init__(self, *fields, label_class=None, **kwargs):
        super().__init__(*fields, **kwargs)
        self.label_class = label_class

    def render(self, form, context, *args, **kwargs):
        if self.label_class is not None:
            context = copy(context)
            context.push(label_class=self.label_class)
        return super().render(form, context, *args, **kwargs)


class BS5Accordion(Accordion):
    """
    Bootstrap5 Accordion menu object. It wraps `AccordionGroup` objects in a
    container. It also allows the usage of accordion-flush, introduced in bootstrap5::

        BS5Accordion(
            AccordionGroup("group name", "form_field_1", "form_field_2"),
            AccordionGroup("another group name", "form_field"),
            flush=True,
            always_open=True
        )
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.flush = kwargs.pop("flush", False)
        self.always_open = kwargs.pop("always_open", False)

        if self.always_open:
            for accordion_group in self.fields:
                accordion_group.always_open = True


class Switch(Field):
    template = "bootstrap5/layout/switch.html"
