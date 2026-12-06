    cur, prose_changed = _strip_outer_prose(cur)
    if prose_changed:
        steps.append("strip_prose_wrapper")

    m_closed = _FENCE_CLOSED_RE.match(cur)
    if m_closed is not None:
        cur = m_closed.group(1).strip()
        steps.append("strip_markdown_fence")
    else:
        m_open = _FENCE_OPEN_RE.match(cur)
        if m_open is not None:
            cur = m_open.group(1).strip()
            steps.append("strip_markdown_fence")
