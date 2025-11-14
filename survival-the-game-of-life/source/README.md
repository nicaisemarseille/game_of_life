# widgets

- First, import widgets: `import widgets`

## widgets.Button
This class is used to draw buttons and decide what to do when they are clicked.
- Initialize the Button object: `button = widgets.Button(center, image)`
- Use the button is your main loop:```
```
while running:
    ...
    if button.draw(surface): # ---> draws the button and returns True at the moment when the button is clicked and False otherwise
        # action to be done when the button is clicked
    ...
```

## widgets.DraggableMono
This class is used to blit a draggable image and decide what to do when it's snapped to a certain destination area.
- Initialize the DraggableMono object: `draggable = widgets.DraggableMono(center, image, destination_rect)`
- Use the draggable object in your main loop:
```
while running:
    ...
    for event in pygame.event.get():
            ...
            draggable.drag_and_drop(event)
            ...
    ...
    if draggable.draw(surface): # ---> draws the draggable object and returns True as long as the draggable is snapped to the destination and False otherwise
        # action to be done when the image is snapped to the destination
    ...
```

## widgets.DraggableMulti
This class is used to blit a draggable image and decide what to do when it is snapped to one of many destination areas.
- Initialize the list of destination areas (you could use: `widgets.rectangles_in_grid(width, height, area, cell_size)` which returns a list of all rectangles of size `(width, height)` that fit well in a grid rectangle `area` with a side for each cell equal to `cell size`).
- Initialize the DraggableMulti object: `draggable = widgets.DraggableMulti(center, image, destination_rect_list)`
- Use the draggable object in your main loop:
```
while running:
    ...
    for event in pygame.event.get():
            ...
            draggable.drag_and_drop(event)
            ...
    ...
    if draggable.draw(surface): # ---> draws the draggable object and returns True as long as the draggable is snapped to one of the destination and False otherwise
        # action to be done when the draggable is snapped to one of the destinations
        # you can use draggable.rect to detect the rectangle that the draggable object is snapped to
    ...
```