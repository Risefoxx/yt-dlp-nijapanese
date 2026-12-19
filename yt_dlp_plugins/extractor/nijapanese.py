from yt_dlp.extractor.common import InfoExtractor
from yt_dlp.utils import ExtractorError, HTTPError, traverse_obj

class NiJapaneseIE(InfoExtractor):
    _VALID_URL = r'https?://(?:www\.)?nijapanese\.com/video/(?P<id>\d+)'

    def _get_title(self, video_id):
        page_data = self._download_json(
            f'https://nijapanese.com/video/{video_id}/__data.json', video_id, fatal=False)
        for node in traverse_obj(page_data, ('nodes', ..., 'data', {list})):
            index = traverse_obj(node, (0, 'pageTitle'))
            if index is not None:
                return traverse_obj(node, (index, {str}))

    def _real_extract(self, url):
        video_id = self._match_id(url)

        token = traverse_obj(self._download_json(
            'https://nijapanese.com/api/v1/playback-token', video_id,
            query={'videoId': video_id}), ('data', 'playbackToken'))

        try:
            formats, subtitles = self._extract_m3u8_formats_and_subtitles(
                'https://nijapanese.com/hls/main.m3u8', video_id, 'mp4',
                query={'playbackToken': token, 'min': 240, 'max': 1080, 'subs': 'yes'})
        except ExtractorError as e:
            if isinstance(e.cause, HTTPError) and e.cause.status == 400:
                error_body = self._parse_json(
                    e.cause.response.read(), video_id, fatal=False) or {}
                raise ExtractorError(
                    traverse_obj(error_body, ('message', {str})) or 'This video requires a paid membership',
                    expected=True)
            raise

        return {
            'id': video_id,
            'title': self._get_title(video_id) or f'Natural Japanese {video_id}',
            'formats': formats,
            'subtitles': subtitles,
        }