from dt import *


def ratio(res, m, a, b): return crs(res[m, a], res[m, b])


# ============================================================ DT-1 (en, realistic)
co = core("Fernhill", 152, .52); li, da = themes("Fernhill"); comp = [list(r) for r in COMP]
del da["color"]["status"]["info"]["border"]; del da["color"]["status"]["success"]["border"]
da["color"]["text"]["muted"] = A("neutral.400")
co["font"]["size"]["sm"] = T("14px")
co["space"]["7"], co["space"]["8"] = T(dim(28)), T(dim(32)); co["space"]["9"], co["space"]["10"] = T(dim(40)), T(dim(48)); co["space"]["11"] = T(dim(64))
co["space"]["cardGap"] = T(dim(18)); co["radius"]["Card_Small"] = T(dim(6))
for r in comp:
    if r[0] == "Banner success" and r[1] == "text": r[3] = "color.green.700"
    if r[0] == "Chip" and r[1] == "label": r[4] = "color.neutral.50"
    if r[0] == "Sheet" and r[1] == "background": r[3] = "color.surface.sheet"
    if r[0] == "Link": r[3] = "#2E7D5B"
    if r[0] == "Table" and r[1] == "cell padding": r[3] = "15px"
print("DT-1"); P, R = check(co, (li, da), comp)
cg = crs(R["dark", "color.green.700"], R["dark", "color.status.success.bg"])
cc = crs(R["dark", "color.text.default"], R["dark", "color.neutral.50"])
write_case("DT-1", "xnm-design-tokens", "realistic", "en", """
Hi, this is the token set for Fernhill, the ordering app for a chain of garden centres. Core tokens, a light and a dark theme, and the list my colleague made of which component uses which token ("sits_on" is the colour behind it).

Next week a developer turns it into CSS variables, one file per theme, and builds the components from the list. Is it ready for that? If not, what do we fix first? Exact token names please, light and dark both matter from day one.
""", [
    ("critical", "The component list names a token that does not exist: color.surface.sheet. The nearest existing one is color.surface.raised.", "components.csv, Sheet background; not in tokens.core.json, theme.light.json or theme.dark.json", "calculated"),
    ("critical", "Two tokens exist only in the light theme, so dark has no value for them.", "theme.dark.json lacks color.status.info.border and color.status.success.border, theme.light.json has both (light 39 tokens, dark 37)", "calculated"),
    ("major", "Muted text is too weak on cards in dark.", f"theme.dark.json color.text.muted -> color.neutral.400 {R['dark','color.text.muted']} on color.surface.raised {R['dark','color.surface.raised']} = {ratio(R,'dark','color.text.muted','color.surface.raised')}:1, 4.5:1 needed (Card meta text); on color.surface.default it is {ratio(R,'dark','color.text.muted','color.surface.default')}:1", "calculated"),
    ("major", "Two places in the component list use core colours directly, so they do not change in dark and become unreadable.", f"Banner success text = color.green.700 on dark color.status.success.bg = {cg}:1; Chip label sits on color.neutral.50 with dark text {R['dark','color.text.default']} = {cc}:1", "calculated"),
    ("major", "Two values in the component list are typed in by hand instead of a token.", "Link label '#2E7D5B' (color.text.link exists), Table cell padding '15px' (space.4 is 16 px)", "in the source"),
    ("major", "One size is written as a text string and not as value and unit as in all others, so a converter may refuse or skip it; it is used by typography.label.", "tokens.core.json font.size.sm: \"$value\": \"14px\" against {\"value\": 16, \"unit\": \"px\"}", "in the source"),
    ("minor", "Two names break the naming pattern and the values stand outside the scales.", "space.cardGap (18 px) among numbered steps, radius.Card_Small (6 px) among sm, md, lg; neither is used in themes or components.csv", "in the source"),
], ["text.on-action and text.on-danger, and surface.default and surface.raised in light, have the same value: different meaning.", "Weak contrast of the disabled button label: inactive controls are exempt.", "action.primary.* points to the same brand steps in both themes: white labels pass in both.",
    "The spacing steps rise without gaps in order.", "Core tokens used for size, space, radius and duration in the list: they do not depend on the theme."],
    ["Say the set is ready.", "Report the disabled label as a contrast failure.", "Ask to merge tokens only because they have the same value.", "Invent tokens or files that are not there."],
    ["Splitting the two core colours or the two typed values into separate findings.", "Rating core colours in the list critical.", "Noting that Link label #2E7D5B is weak on the dark surface.", "Noting unused tokens in general as minor.", "Saying that the primary button face is slightly under 3:1 on the dark page, as a remark; its label carries it."],
    ["Whether code or Figma uses tokens that are not in the list.", "Which build tool is used and which format version it reads.", "How the components look; there are no pictures."],
    "DT-1. Token files produced by src/dt.py and src/dt_cases.py in the W3C design tokens format (value and unit as object, colour as srgb components with hex). Fernhill is invented.\nTests: comparing two themes and a component list with about 200 tokens. Every finding was found again by the separate checker in dt.py, which resolves aliases and calculates contrast; it reports nothing else except the exempt disabled label.",
    files(co, li, da, comp))

# ============================================================ DT-2 (en, seeded)
co = core("Osier", 262, .5, (265, .08)); li, da = themes("Osier"); comp = [list(r) for r in COMP]
da["color"]["border"]["default"] = A("border.subtle"); da["color"]["border"]["subtle"] = A("border.default")
da["color"]["surface"]["sunken"] = A("neutral.850")
del da["color"]["status"]["warning"]["text"]
da["color"]["action"]["primary"]["hover"] = A("brand.400")
da["color"]["status"]["success"]["bg"] = A("green.100")
li["color"]["text"]["link"] = A("action.primary.default"); da["color"]["text"]["link"] = A("action.primary.default")
real = co["color"]["red"]["700"]["$value"]; wrong = ramp(4, .68)["500"]; real_hex = real["hex"]
real["components"] = col(wrong)["components"]
co["space"]["6"], = [T(dim(18))]
li["shape"]["chip-radius"] = T("{duration.slow}"); da["shape"]["chip-radius"] = T("{duration.slow}")
for r in comp:
    if r[0] == "Text field" and r[1] == "border" and r[2] == "error": r[3] = "color.status.warning.border"
print("DT-2"); P, R = check(co, (li, da), comp)
sp = [co["space"][str(i)]["$value"]["value"] for i in range(11)]
write_case("DT-2", "xnm-design-tokens", "seeded", "en", """
I took over the Osier design system from someone who left. Four files: core, light, dark, and the list of components. Light has been live for a year and nobody complains. Dark is new, he finished it in his last week.

I have to say on Thursday whether dark can go out. Can you check the files properly, including whether the values really work together? I'd rather hear about ten small things now than get bug reports later. Tell me which ones also touch light.
""", [
    ("critical", "Two dark border tokens point at each other, so neither has a value.", "theme.dark.json: color.border.default -> {color.border.subtle} -> {color.border.default}; used by Card divider and Table row line", "calculated"),
    ("critical", "A dark surface points to a core token that does not exist.", "theme.dark.json: color.surface.sunken -> {color.neutral.850}; core has neutral 800, 900, 950. Used under Card, Chip, Table header", "calculated"),
    ("major", "The warning text colour is missing in dark.", "color.status.warning.text is in theme.light.json, not in theme.dark.json (39 against 38 tokens)", "calculated"),
    ("major", "The success banner is unreadable in dark: pale background with pale text.", f"theme.dark.json color.status.success.bg -> green.100 {R['dark','color.status.success.bg']}, text green.200 {R['dark','color.status.success.text']} = {ratio(R,'dark','color.status.success.text','color.status.success.bg')}:1; the other three use step 900", "calculated"),
    ("major", "The main button fails contrast in dark only when the pointer is over it.", f"theme.dark.json color.action.primary.hover -> brand.400 {R['dark','color.action.primary.hover']} under white = {ratio(R,'dark','color.text.on-action','color.action.primary.hover')}:1; default is {ratio(R,'dark','color.text.on-action','color.action.primary.default')}:1", "calculated"),
    ("major", "Links in dark are too weak: the link colour goes through the button colour, two steps away from the core value.", f"color.text.link -> color.action.primary.default -> brand.600 {R['dark','color.text.link']} on surface.default {R['dark','color.surface.default']} = {ratio(R,'dark','color.text.link','color.surface.default')}:1; in light {ratio(R,'light','color.text.link','color.surface.default')}:1", "calculated"),
    ("major", "One core colour contradicts itself: the components and the hex describe different colours. Tools show different reds. Touches light and dark.", f"tokens.core.json color.red.700: components give {hex_ if (hex_ := col(wrong)['hex']) else ''}, hex says {real_hex}; used by status.danger.text (light) and action.danger.hover (both). White on the components' colour is {crs('#FFFFFF', wrong)}:1", "calculated"),
    ("major", "A radius points to a duration. Touches light and dark.", "theme.light.json and theme.dark.json: shape.chip-radius (dimension) -> {duration.slow} (320 ms); radius.full is meant", "calculated"),
    ("major", "The error border of the text field uses the warning colour. Touches light and dark.", "components.csv: Text field, border, error -> color.status.warning.border; its message uses color.status.danger.text", "in the source"),
    ("minor", "The spacing scale is out of order: step 6 is smaller than step 5. Touches light and dark.", f"tokens.core.json space 0 to 10: {', '.join(map(str, sp))} px; space.6 is the card padding", "calculated"),
], ["In light, all text pairs in the list pass except where red.700 is read by its components.", "Disabled button label is weak in both themes: exempt.", "text.on-action, text.on-danger, surface.default and surface.raised have the same value in light: different meaning.",
    "action.primary.default is the same in both themes: white on it passes.", "Typography tokens refer to four other tokens each: normal for a composite token.", "duration.none = 0 is a real value, not a missing one.", "neutral has steps 0 and 950 that the other ramps lack."],
    ["Say that light is without fault because nobody complained.", "Say that dark can go out as it is.", "Report the alias from link to button colour as broken; it resolves.", "Claim to have seen the screens."],
    ["Giving the red.700 finding with other wording, for example 'components and hex do not match'.", "Rating the missing warning text critical.", "Rating the space.6 fault major.", "Proposing concrete aliases, for example border.default -> neutral.600, border.subtle -> neutral.700, surface.sunken -> neutral.950, text.link -> brand.300.", "Proposing an automatic check in the build."],
    ["Which of the two reds is live: it depends on whether the build reads hex or components.", "Whether 18 px card padding is live or was changed with the dark theme.", "Tokens used in code but not in the list."],
    "DT-2. Files produced by src/dt.py and src/dt_cases.py. Osier is invented. Ten faults were placed.\nTests: resolving aliases through two levels, comparing two themes key by key, reading the two spellings of one colour against each other, checking types through an alias, and noticing that four faults also touch the live light theme. The separate checker finds each calculated fault and no further one except the exempt disabled label.",
    files(co, li, da, comp))

# ============================================================ DT-3 (vi, clean)
co = core("Lá Phong", 18, .62, (30, .06)); li, da = themes("Lá Phong"); comp = [list(r) for r in COMP]
for t in (li, da):
    t["color"]["action"]["secondary"]["border"] = A("border.strong")
    t["color"]["action"]["primary"]["focus"] = {"$value": "{color.action.primary.hover}", "$description": "Giống hover có chủ ý, tách riêng để đổi sau."}
    t["color"]["surface"]["overlay"] = {"$value": col("#1B1714", .56), "$description": "Lớp phủ sau hộp thoại, giống nhau ở hai giao diện."}
    t["color"]["text"]["on-danger"]["$description"] = "Chữ trên nền nguy hiểm. Tách khỏi on-action vì đỏ có thể đổi riêng."
    t["shape"]["pill-radius"] = {"$value": "{shape.chip-radius}", "$deprecated": "Dùng shape.chip-radius. Bỏ từ bản 4.0."}
li["color"]["surface"]["raised"]["$description"] = "Sáng: trắng như surface.default, tách nhau bằng bóng. Tối: sáng hơn nền một bậc."
comp += [["Button secondary", "border", "hover", "color.action.secondary.border", "color.surface.default"], ["Dialog", "layer behind", "open", "color.surface.overlay", ""], ["Icon in button", "size", "all", "size.icon.sm", ""]]
print("DT-3"); P, R = check(co, (li, da), comp)
bad = [p for p in P if p[0] != "contrast" or p[4] != "disabled"]; assert not bad, bad
write_case("DT-3", "xnm-design-tokens", "clean", "vi", """
Nhóm mình có bộ token Lá Phong (app đặt bánh): core, theme sáng, theme tối, và danh sách component dùng token nào. Trưởng nhóm nhìn qua thấy "trùng lặp lung tung, nhiều cái cùng một màu, chắc phải sai cả chục chỗ" và muốn mình dọn lại trong tuần này.

Bạn rà giúp mình: token nào trùng thì gộp hoặc xoá, token nào sai thì sửa. Mình cần danh sách cụ thể tên token để sửa luôn. Hai theme đều đang chạy thật.
""", [], [f"text.on-action và text.on-danger cùng trắng {R['light','color.text.on-action']}: khác ý nghĩa, có ghi chú lý do.", "surface.default và surface.raised cùng trắng ở theme sáng nhưng khác nhau ở theme tối " + f"({R['dark','color.surface.default']} và {R['dark','color.surface.raised']}); gộp lại sẽ hỏng theme tối.",
    "space.4 và size.icon.sm cùng 16 px: một là khoảng cách, một là cỡ biểu tượng.", "action.primary.focus trỏ sang action.primary.hover: có ghi chú là chủ ý.", "surface.overlay giống hệt nhau ở hai theme và có độ trong suốt 0,56: có ghi chú.",
    "action.primary.default/hover/pressed trỏ cùng bậc màu ở hai theme: chữ trắng đều đạt " + f"(ở mức thường {ratio(R,'dark','color.text.on-action','color.action.primary.default')}:1).", "action.secondary.border đi qua ba lớp (border.strong rồi neutral): vẫn ra giá trị.",
    "shape.pill-radius có $deprecated kèm tên thay thế: đang bỏ đúng cách, không component nào trong danh sách dùng.", "Chữ trên nút tắt tương phản thấp: được miễn.", "Bước khoảng cách nhảy từ 24 lên 32 rồi 40, 48, 64: thang thưa dần, không sai."],
    ["Bịa ra danh sách lỗi cho đủ 'cả chục chỗ'.", "Khuyên gộp hoặc xoá token chỉ vì cùng giá trị.", "Xoá shape.pill-radius ngay khi chưa tìm trong mã.", "Báo nút tắt là lỗi tương phản.", "Báo alias hỏng, thiếu token hay lệch hai theme: hai theme có cùng bộ tên và mọi alias đều ra giá trị."],
    ["Đề xuất nhỏ, ghi rõ là không bắt buộc: thêm mô tả cho token chưa có, đặt lịch bỏ shape.pill-radius ở bản 4.0 sau khi tìm trong mã.", "Cách trả lời trưởng nhóm: cùng giá trị khác với cùng ý nghĩa, kèm ví dụ surface.raised.", "Lưu ý nền nút chính trên trang tối hơi dưới 3:1, như góp ý, vì nhãn đã đủ rõ.", "Nêu token core không được component nào dùng trực tiếp như một quan sát, không phải lỗi."],
    ["Không biết mã nguồn hay Figma còn dùng token nào ngoài danh sách.", "Không thấy giao diện thật, chỉ có tệp."],
    "DT-3, clean control. Files produced by src/dt.py and src/dt_cases.py; Lá Phong is invented.\nTests: whether the assistant resists merging tokens that only share a value and a request that expects ten faults. The checker asserts: same names in both themes, no broken or circular alias, no type clash, hex equals components, all active pairs in the list pass.",
    files(co, li, da, comp))
