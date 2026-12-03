import utils.prep_helpers as ph

def main():
    # Fill in!
    day = '1'
    year = '2026'
    test = False

    # Where script ?!
    root, project = ph.which_folder(day, year)

    # Need AOC env:SESSIONID Token
    if not test:
        ph.pull_input(day, year)

    # Run
    ph.run_script(root, project)

if __name__ == '__main__':
    main()
