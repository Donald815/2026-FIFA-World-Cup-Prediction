"""
Flag helpers for team and host-country display.

We keep emoji output for plain-text Streamlit widgets such as selectboxes,
and use image-based flags for HTML-rendered cards/tables because browser
emoji support can be inconsistent across environments.
"""

from html import escape

FLAG_EMOJI = {
    "Algeria": "\U0001f1e9\U0001f1ff",
    "Argentina": "\U0001f1e6\U0001f1f7",
    "Australia": "\U0001f1e6\U0001f1fa",
    "Austria": "\U0001f1e6\U0001f1f9",
    "Belgium": "\U0001f1e7\U0001f1ea",
    "Brazil": "\U0001f1e7\U0001f1f7",
    "Canada": "\U0001f1e8\U0001f1e6",
    "Cape Verde": "\U0001f1e8\U0001f1fb",
    "Colombia": "\U0001f1e8\U0001f1f4",
    "Croatia": "\U0001f1ed\U0001f1f7",
    "Curaçao": "\U0001f1e8\U0001f1fc",
    "Ecuador": "\U0001f1ea\U0001f1e8",
    "Egypt": "\U0001f1ea\U0001f1ec",
    "England": "\U0001f3f4\U000e0067\U000e0062\U000e0065\U000e006e\U000e0067\U000e007f",
    "France": "\U0001f1eb\U0001f1f7",
    "Germany": "\U0001f1e9\U0001f1ea",
    "Ghana": "\U0001f1ec\U0001f1ed",
    "Haiti": "\U0001f1ed\U0001f1f9",
    "Iran": "\U0001f1ee\U0001f1f7",
    "Ivory Coast": "\U0001f1e8\U0001f1ee",
    "Japan": "\U0001f1ef\U0001f1f5",
    "Jordan": "\U0001f1ef\U0001f1f4",
    "Mexico": "\U0001f1f2\U0001f1fd",
    "Morocco": "\U0001f1f2\U0001f1e6",
    "Netherlands": "\U0001f1f3\U0001f1f1",
    "New Zealand": "\U0001f1f3\U0001f1ff",
    "Norway": "\U0001f1f3\U0001f1f4",
    "Panama": "\U0001f1f5\U0001f1e6",
    "Paraguay": "\U0001f1f5\U0001f1fe",
    "Portugal": "\U0001f1f5\U0001f1f9",
    "Qatar": "\U0001f1f6\U0001f1e6",
    "Saudi Arabia": "\U0001f1f8\U0001f1e6",
    "Scotland": "\U0001f3f4\U000e0067\U000e0062\U000e0073\U000e0063\U000e0074\U000e007f",
    "Senegal": "\U0001f1f8\U0001f1f3",
    "South Africa": "\U0001f1ff\U0001f1e6",
    "South Korea": "\U0001f1f0\U0001f1f7",
    "Spain": "\U0001f1ea\U0001f1f8",
    "Switzerland": "\U0001f1e8\U0001f1ed",
    "Tunisia": "\U0001f1f9\U0001f1f3",
    "USA": "\U0001f1fa\U0001f1f8",
    "Uruguay": "\U0001f1fa\U0001f1fe",
    "Uzbekistan": "\U0001f1fa\U0001f1ff",
    "TBD (UEFA Path A)": "\U0001f3f3\ufe0f",
    "TBD (UEFA Path B)": "\U0001f3f3\ufe0f",
    "TBD (UEFA Path C)": "\U0001f3f3\ufe0f",
    "TBD (UEFA Path D)": "\U0001f3f3\ufe0f",
    "TBD (IC Path 1)": "\U0001f3f3\ufe0f",
    "TBD (IC Path 2)": "\U0001f3f3\ufe0f",
}

TEAM_FLAG_CODES = {
    "Algeria": "dz",
    "Argentina": "ar",
    "Australia": "au",
    "Austria": "at",
    "Belgium": "be",
    "Brazil": "br",
    "Canada": "ca",
    "Cape Verde": "cv",
    "Colombia": "co",
    "Croatia": "hr",
    "Curaçao": "cw",
    "Ecuador": "ec",
    "Egypt": "eg",
    "France": "fr",
    "Germany": "de",
    "Ghana": "gh",
    "Haiti": "ht",
    "Iran": "ir",
    "Ivory Coast": "ci",
    "Japan": "jp",
    "Jordan": "jo",
    "Mexico": "mx",
    "Morocco": "ma",
    "Netherlands": "nl",
    "New Zealand": "nz",
    "Norway": "no",
    "Panama": "pa",
    "Paraguay": "py",
    "Portugal": "pt",
    "Qatar": "qa",
    "Saudi Arabia": "sa",
    "Senegal": "sn",
    "South Africa": "za",
    "South Korea": "kr",
    "Spain": "es",
    "Switzerland": "ch",
    "Tunisia": "tn",
    "USA": "us",
    "Uruguay": "uy",
    "Uzbekistan": "uz",
}

SPECIAL_FLAG_URLS = {
    "England": "https://upload.wikimedia.org/wikipedia/commons/b/be/Flag_of_England.svg",
    "Scotland": "https://upload.wikimedia.org/wikipedia/commons/1/10/Flag_of_Scotland.svg",
}

COUNTRY_FLAG_CODES = {
    "Canada": "ca",
    "Mexico": "mx",
    "USA": "us",
}


def _flag_img_html(url: str, label: str, size: str) -> str:
    return (
        f'<img src="{url}" alt="{escape(label)} flag" '
        f'style="width:{size}; height:auto; aspect-ratio:4/3; object-fit:cover; '
        f'vertical-align:-0.15em; border-radius:2px; box-shadow:0 0 0 1px rgba(255,255,255,0.12);">'
    )


def get_flag(team_name: str) -> str:
    """Return a plain-text flag for non-HTML contexts."""
    return FLAG_EMOJI.get(team_name, "\U0001f3f3\ufe0f")


def get_flag_html(team_name: str, size: str = "1.35em") -> str:
    """Return HTML for a team flag image, with emoji fallback for TBD entries."""
    if team_name in SPECIAL_FLAG_URLS:
        return _flag_img_html(SPECIAL_FLAG_URLS[team_name], team_name, size)

    code = TEAM_FLAG_CODES.get(team_name)
    if code:
        return _flag_img_html(f"https://flagcdn.com/{code}.svg", team_name, size)

    return f'<span style="font-size:{size}; vertical-align:-0.08em;">{escape(get_flag(team_name))}</span>'


def team_with_flag(team_name: str) -> str:
    """Return plain text for widgets that do not render HTML."""
    flag = get_flag(team_name)
    return f"{flag} {team_name}"


def team_with_flag_html(team_name: str, size: str = "1.15em") -> str:
    """Return HTML with an inline flag image and escaped team name."""
    return f'{get_flag_html(team_name, size=size)} {escape(team_name)}'


def get_country_flag_html(country_name: str, size: str = "1.15em") -> str:
    """Return HTML for host country flags."""
    code = COUNTRY_FLAG_CODES.get(country_name)
    if code:
        return _flag_img_html(f"https://flagcdn.com/{code}.svg", country_name, size)
    return escape(country_name)


def country_with_flag_html(country_name: str, size: str = "1.15em") -> str:
    """Return HTML with an inline country flag and escaped country name."""
    flag = get_country_flag_html(country_name, size=size)
    return f"{flag} {escape(country_name)}"
