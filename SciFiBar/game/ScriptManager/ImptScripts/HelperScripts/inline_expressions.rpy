################################################################################
## Inline Python for Ren'Py
##
## This script will parse dialogue for a format similar to fstrings which
## will be evaluated as a Python expression before being displayed in dialogue.
## It shouldn't be used in preference to normal "[variable]" syntax for regular
## variables, but can be used where Ren'Py interpolation falls short.
##
## There are two versions: the first encloses the expression in <>, and
## the second uses a special keyword with curly braces: {expr: }
## The first is simpler to type out, so it is the default. However, if you use
## <> in your script, you need to either cancel it out with \< or use the
## second version to avoid having to modify your script.
## The line to switch from version 1 to version 2 is marked below with the
## comment ## SWITCH TO VERSION 2 HERE ##.
##
## Examples ####################################################################
## $ guest_list = ["Xia", "Zoran", "Ashwin"]
## # VERSION 1
## "It looks like <', '.join(guest_list[:-1])>, and <guest_list[-1]> are coming."
## # VERSION 2
## "It looks like {expr: ', '.join(guest_list[:-1])}, and {expr: guest_list[-1]} are coming."
##
## This will display as:
## "It looks like Xia, Zoran, and Ashwin are coming."
##
##
## # VERSION 1
## "You have <player.get_HP()> HP left."
## # VERSION 2
## "You have {expr: player.get_HP()} HP left."
##
## This presupposes a class method get_HP() which returns an integer. But, in
## short, you can do function calls after {expr:
## Importantly however, these function calls should not have side effects! They
## may be evaluated in advance of being displayed to the player, so the function
## should not modify global values when called, just read them. That said, a
## function *can* rely on reading information that may change shortly before it
## is displayed.
##
##
## $ current_person = "xia"
## $ points_dict = {"xia" : 10, "zoran" : 5, "ashwin" : 3}
## # VERSION 1
## "You have <points_dict[current_person]> points with [current_person!c]."
## # VERSION 2
## "You have {expr: points_dict[current_person]} points with [current_person!c]."
##
## This will display as:
## "You have 10 points with Xia."
## This is more flexible than Ren'Py's interpolation, which won't let you
## use a variable as a key for a dictionary in-line.
##
## And much more is possible! Basically if it can be evaluated as a Python
## expression, you can put it between <> (version 1) or after {expr: (version 2)
## and it will be evaluated when that line of dialogue is shown. This includes
## string methods, math, function calls, and more.
## If you're looking for inline conditionals, however, I suggest my other
## tool, which you can find for free here:
## https://feniksdev.itch.io/inline-conditions-for-renpy
##
## If you use this code in your project,
## please credit me as Feniks @ feniksdev.com
## Also consider tossing me a ko-fi @ https://ko-fi.com/fen
################################################################################

init 5 python:
    ## SWITCH TO VERSION 2 HERE ##
    ## Here you can pick which version you'd like to use. Just change this
    ## to say:
    # parse_general_expression = parse_general_expression_ver2
    ## if you want the {expr: } version instead of <>
    parse_general_expression = parse_general_expression_ver1

    ## This bit of code ensures you can still have a say_menu_text_filter
    ## that won't conflict with any other filters you have set.
    if config.say_menu_text_filter is None:
        config.say_menu_text_filter = parse_general_expression
    else:
        ORIGINAL_FILTER = config.say_menu_text_filter
        config.say_menu_text_filter = lambda s: ORIGINAL_FILTER(parse_general_expression(s))

init python:
    from re import findall

    def parse_general_expression_ver1(s):
        """
        Uses <> to denote a general expression, which will be evaluated as a
        Python expression before being displayed in dialogue.
        """
        if renpy.game.lint:
            return s
        ## Search for <>. Note that \<> will cancel it out.
        pattern = "(?<!\\\)<[^>]*>"
        matches = findall(pattern, s)
        for match in matches:
            ## Grab the thing inside <>
            express = match[1:-1].strip()
            ## Evaluate it as a python expression
            express = eval(express)
            if not isinstance(express, basestring):
                express = str(express)
            ## Pop that into the string
            s = s.replace(match, express)

        ## If there's a \<, then replace it with just < to display
        pattern = "\\\<[^>]*>"
        matches = findall(pattern, s)
        for match in matches:
            s = s.replace(match, match[1:])
        return s

    def parse_general_expression_ver2(s):
        """
        Provides an expr "expression" tag for Ren'Py which acts like an fstring.
        """
        if renpy.game.lint:
            ## Turn it into version 1 for linting
            ## First, cancel any existing <, so long as it isn't inside
            ## {expr: } or any other text tag (like conditions).
            inside_expr = False
            new_s = ""
            for c in s:
                if c == "{":
                    inside_expr = True
                elif c == "}":
                    inside_expr = False
                elif c == "<" and not inside_expr:
                    new_s += "\\"
                new_s += c

            s = new_s

            ## Now replace {expr: with <>
            pattern = '{expr:[^\}]*}'
            mch = "{expr:"
            matches = findall(pattern, s)
            for match in matches:
                ## match has a string like "{expr: 1+1}"
                ## Grab the bit in parentheses after expr:
                express = match[len(mch):-1].strip()
                ## Pop that into the string
                s = s.replace(match, "<" + express + ">")
            return s

        pattern = '{expr:[^\}]*}'
        mch = "{expr:"
        matches = findall(pattern, s)
        for match in matches:
            ## match has a string like "{expr: 1+1}"
            ## Grab the bit in parentheses after expr:
            express = match[len(mch):-1].strip()
            ## Evaluate it as a python expression
            express = eval(express)
            if not isinstance(express, basestring):
                express = str(express)
            ## Pop that into the string
            s = s.replace(match, express)
        return s

################################################################################
## Code to archive these files for a distributed game. Do not remove.
init python:
    build.classify("**inline_expressions.rpy", None)
    build.classify("**inline_expressions.rpyc", "archive")
################################################################################