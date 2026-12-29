# Map layers and labels

Adapt the same neighborhood map to the reader's task. Write down the question first and give the most relevant objects visual priority.

| Task | Keep prominent | Yield space first |
|---|---|---|
| Locate a selected store | Selection marker, name, adjoining streets and intersection | Unrelated businesses and building details |
| See the next turn | Current position, continuous route, turn and destination street | Points of interest over the line and repeated street names |
| Compare district metrics | Data colors, boundaries, orientation labels and legend | Parks or water in competing colors and secondary roads |

## Test three scales at a busy junction

Choose a real intersection with clustered markers, a route and long names. For store search, the **city** view establishes orientation, main districts and destination. Cluster crowded points while keeping the selection visible. The **neighborhood** view reveals nearby options and major street names. The **junction** view adds available entrances and addresses. In navigation, prioritize the route over unrelated icons and keep turn cues clear. Check that the destination remains findable after each switch.

- Offset point labels, follow lines with names and keep area names within boundaries. Resolve collisions by moving or dropping low-priority names before shrinking all text.
- If street names appear to float on dark maps, restore road contrast with the ground. Hide minor road names together with their roads at scales where they add little.
- Test each scale and label appearance threshold at the narrowest target viewport. Check static maps at print size and add a detail inset when the overview cannot show the junction.

Adapted from Mapbox's [cartography skill](https://github.com/mapbox/mapbox-agent-skills/blob/e0cc1e11dcfa503235cb3b543993e06c98870fa1/skills/mapbox-cartography/SKILL.md), [scenarios](https://github.com/mapbox/mapbox-agent-skills/blob/e0cc1e11dcfa503235cb3b543993e06c98870fa1/skills/mapbox-cartography/references/scenarios.md) and [testing checklist](https://github.com/mapbox/mapbox-agent-skills/blob/e0cc1e11dcfa503235cb3b543993e06c98870fa1/skills/mapbox-cartography/references/performance-testing.md) (MIT). Layer hierarchy and collision handling are tested at a busy junction in place of platform-specific zoom levels.

[mapbox · MIT](../THIRD_PARTY_LICENSES/mapbox--mapbox-agent-skills.txt)
