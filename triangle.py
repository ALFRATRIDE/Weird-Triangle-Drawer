def weird_triangle(input_fill_color: str | None = None, input_line_color: str | None = None):
    """
    ##### This is quite the weird triangle
    
    :param input_fill_color: This is the color that is going to be inside of the weird triangle 
    :type input_fill_color: str | None
    :param input_line_color: This is the color of the line that is going around the weird triangle
    :type input_line_color: str | None

    Imports : 
        [turtle](https://docs.python.org/3/library/turtle.html)
    """
    try:
        import turtle as t
    except ImportError:
        print(ImportWarning)

    t.Screen().title("Triangle")
    
    #checks for input of the line color
    if input_line_color != None:
        line_color = t.color(input_line_color)
    else:
        t.color = t.color

    #checks for the input of the fill color
    if input_fill_color != None:
        fill_color = t.fillcolor(input_fill_color)
        t.begin_fill()

    t.begin_poly()
    _coords = [t.forward(100),
                t.left(50),
                t.forward(100),
                t.left(160), 
                t.forward(100), 
                t.right(10), 
                t.forward(80)
            ]

    if input_fill_color != None:
        t.end_fill()

    t.end_poly()
    polygon = t.get_poly()

    try:
        t.hideturtle()
    except:
        t.ht()

    t.mainloop()
    return polygon

# yo. . .
if __name__ == "__main__":
    weird_triangle(input_fill_color="green", input_line_color="red")