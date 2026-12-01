"""Conditional screening-window arithmetic; no biological responses."""
import json

PERIOD = 720
LAGS = tuple(range(30, 181))
WIDTHS = (342, 372)


def audit():
    rows = []
    for w in WIDTHS:
        worlds = [{(t + lag) % PERIOD for t in range(w)} for lag in LAGS]
        possible = set.union(*worlds)
        common = set.intersection(*worlds)
        assert len(possible) == w + LAGS[-1] - LAGS[0]
        assert len(common) == w - (LAGS[-1] - LAGS[0])
        assert possible == set(range(LAGS[0], w + LAGS[-1]))
        assert common == set(range(LAGS[-1], w + LAGS[0]))
        # Phase invariance of coverage under arbitrary rotation.
        for shift in (1, 179, 360, 719):
            shifted = [{(t+shift) % PERIOD for t in s} for s in worlds]
            assert len(set.union(*shifted)) == len(possible)
            assert len(set.intersection(*shifted)) == len(common)
        rows.append(dict(entry_minutes=w, possible_exit_minutes=len(possible),
                         common_exit_minutes=len(common),
                         outside_all_lags_minutes=PERIOD-len(possible),
                         entry_fraction=w/PERIOD,
                         possible_fraction=len(possible)/PERIOD,
                         common_fraction=len(common)/PERIOD))
    return dict(status='CONDITIONAL_CONTIGUOUS_SCREENING_WINDOW_ONLY',
                period_minutes=PERIOD, lag_minute_range=[30,180],
                lag_worlds_on_verification_grid=len(LAGS), rows=rows,
                raw_response_rows=0, biological_scores=0)


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2))
