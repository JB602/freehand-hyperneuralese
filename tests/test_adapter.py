import sys
from pathlib import Path
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'adapter'))
import launch
import night_grips


class Adapter(unittest.TestCase):
    task = 'Write totals for sales.csv grouped by region to out.csv. Verify two decimals half-even.'

    def test_route_once(self):
        result = launch.optimize(self.task)
        self.assertIn('--round 2 half-even --verify', result)
        self.assertEqual(launch.optimize(result), result)

    def test_no_implicit_rules(self):
        for text in ('hello', '/' + self.task, self.task + ' or half-up', self.task[:-10],
                     self.task.replace('Verify', 'Show'), 'x' * 4000 + self.task):
            self.assertEqual(launch.optimize(text), text)

    def test_local_review(self):
        with patch.object(launch, 'brief', return_value='brief') as collect:
            for trust, answers, runs, sends in [(False, [], 0, 0), (True, [0], 0, 0),
                                                 (True, [1, 0], 1, 0), (True, [1, 1], 1, 1)]:
                collect.reset_mock()
                app = Mock(cwd=Path.cwd())
                app.trusted.return_value = trust
                app.select.side_effect = answers
                app.wait.side_effect = lambda label, callback: (True, callback())
                launch.fix(app, 'src')
                self.assertEqual(collect.call_count, runs)
                self.assertEqual(app.start_turn.call_count, sends)

    def test_frames(self):
        for light in (True, False):
            frames = set()
            for phase in range(60):
                rows = night_grips.banner_frame(phase, light)
                self.assertEqual([len(row) for row in rows], [37] * 18)
                frames.add(tuple(row.plain for row in rows))
            self.assertEqual(len(frames), 60)

    def test_startup(self):
        from freehand import ui
        import hn_globe
        import icon_studies
        with patch.object(icon_studies, 'CHOICE') as choice, patch.object(ui.Interactive, 'print_banner'), \
                patch('axis_spin.animate') as animate, patch.object(ui, 'plan_text', return_value='Using test'):
            choice.read_text.return_value = 'night:1'
            hn_globe.install(ui)
            app = SimpleNamespace(agent=SimpleNamespace(cfg={'model': 'mock'}), cwd=Path.cwd(),
                                  renderer=SimpleNamespace(p=ui.style.PALETTES['dark']))
            console = Mock(width=100, height=32)
            ui.Interactive.print_banner(app, console)
            animate.assert_called_once()
            block = console.print.call_args.args[0]
            frame = block.build()
            self.assertEqual(len(frame.renderables), 18)
            self.assertIn(night_grips.banner_frame(12, False)[8].plain, frame.renderables[8].plain)
