#!/usr/bin/env python3

import xml.etree.ElementTree as ET

def get_paths(root):
    frontier = [root]

    while frontier:
        cur_loc = frontier.pop()
        print(cur_loc.tag)

        if "path" == cur_loc.tag:
            yield cur_loc

        frontier.extend(cur_loc[:])
    

def parseXML(in_filename, out_filename):
    ns = {"": "http://www.w3.org/2000/svg"}

    ET.register_namespace("", ns[""])
    tree = ET.parse(in_filename)
    root = tree.getroot()

    cur_path_id = 0
    for path in root.findall(".//path", ns):
        path.attrib["path_id"] = str(cur_path_id)
        print(path)
        cur_path_id += 1

    tree.write(out_filename, xml_declaration = True)

if __name__ == "__main__":
    parseXML("states.svg", "states_mod.svg")