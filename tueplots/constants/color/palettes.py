"""Predefined colour palettes (:mod:`tueplots.constants.color.palettes`).

Offers curated colour sets for consistent and visually appealing plots.
"""

import numpy as np

from tueplots.constants.color import rgb

tue_primary = np.array(
    [
        rgb.tue_red,
        rgb.tue_dark,
        rgb.tue_gray,
        rgb.tue_gold,
        rgb.tue_lightgold,
    ]
)
"""Primary corporate colors of the University of Tübingen."""

tue_secondary = np.array(
    [
        rgb.tue_darkblue,
        rgb.tue_blue,
        rgb.tue_lightblue,
        rgb.tue_lightgreen,
        rgb.tue_green,
        rgb.tue_darkgreen,
        rgb.tue_ocre,
        rgb.tue_violet,
        rgb.tue_mauve,
        rgb.tue_lightorange,
        rgb.tue_orange,
        rgb.tue_brown,
    ]
)
"""Secondary corporate colors of the University of Tübingen."""

tue_plot = np.array(
    [
        rgb.tue_red,
        rgb.tue_dark,
        rgb.tue_gold,
        rgb.tue_blue,
        rgb.tue_gray,
        rgb.tue_green,
        rgb.tue_ocre,
        rgb.tue_violet,
        rgb.tue_mauve,
        rgb.tue_brown,
    ]
)
"""A mix of the primary and secondary colors from tue TUE color palette(s), ordered in a way that provides okay(ish) color contrast."""

tue_plot_dark_bg = np.array(
    [
        rgb.tue_lightgold,
        rgb.tue_red,
        rgb.tue_lightblue,
        rgb.tue_gray,
        rgb.tue_lightgreen,
        rgb.tue_ocre,
        rgb.tue_violet,
        rgb.tue_mauve,
        rgb.tue_brown,
    ]
)
"""A mix of the primary and secondary colors from tue TUE color palette(s), ordered in a way that provides okay(ish) color contrast when plotting on dark background."""

pn = np.array(
    [
        rgb.pn_blue,
        rgb.pn_green,
        rgb.pn_orange,
        rgb.pn_gray,
        rgb.pn_red,
    ]
)
"""Colors used for probnum.org."""

paultol_bright = np.array(
    [
        "4477AA",
        "EE6677",
        "228833",
        "CCBB44",
        "66CCEE",
        "AA3377",
        "BBBBBB",
    ]
)
"""Bright colors.

From Paul Tol's website: https://sronpersonalpages.nl/~pault/.
"""

paultol_high_contrast = np.array(["004488", "DDAA33", "BB5566"])
"""High-contrast colors.

From Paul Tol's website: https://sronpersonalpages.nl/~pault/.
"""

paultol_muted = np.array(
    [
        "CC6677",
        "332288",
        "DDCC77",
        "117733",
        "88CCEE",
        "882255",
        "44AA99",
        "999933",
        "AA4499",
        "DDDDDD",
    ]
)
"""Muted colors.

From Paul Tol's website: https://sronpersonalpages.nl/~pault/.
"""


paultol_medium_contrast = np.array(
    [
        "EECC66",
        "EE99AA",
        "6699CC",
        "997700",
        "994455",
        "004488",
    ]
)
"""Medium-contrast colors.

From Paul Tol's website: https://sronpersonalpages.nl/~pault/.
"""


paultol_vibrant = np.array(
    [
        "0077BB",
        "33BBEE",
        "009988",
        "EE7733",
        "CC3311",
        "EE3377",
        "BBBBBB",
    ]
)
"""Vibrant colors.

From Paul Tol's website: https://sronpersonalpages.nl/~pault/.
"""


paultol_light = np.array(
    [
        "77AADD",
        "99DDFF",
        "44BB99",
        "BBCC33",
        "AAAA00",
        "EEDD88",
        "EE8866",
        "FFAABB",
        "DDDDDD",
    ]
)
"""Light colors.

From Paul Tol's website: https://sronpersonalpages.nl/~pault/.
"""


viscid_colorblind = np.array(
    [
        "004358",
        "FD7400",
        "3DA88E",
        "83522B",
        "00D4FD",
        "E2D893",
    ]
)
"""
Color palette designed for individuals with color vision deficiencies.

From  https://viscid-hub.github.io/Viscid-docs/docs/dev/index.html
"""

rdbu_r = np.array(
    [
        "67001f",
        "b2182b",
        "d6604d",
        "f4a582",
        "fddbc7",
        "d1e5f0",
        "92c5de",
        "4393c3",
        "2166ac",
        "053061",
    ]
)
"""Uniformly spaced colors from matplotlib's RdBu_r colormap."""
viridis = np.array(
    [
        "440154",
        "482677",
        "404387",
        "2a788e",
        "22a884",
        "7ad151",
        "fde725",
    ]
)
"""Uniformly spaced colors from matplotlib's viridis colormap."""
