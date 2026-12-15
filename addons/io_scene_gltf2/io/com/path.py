# Copyright 2018-2023 The glTF-Blender-IO authors.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import sys
from urllib.parse import unquote, quote
from os.path import abspath, normpath
from os import sep


def uri_to_path(uri):
    uri = uri.replace('\\', '/')  # Some files come with \\ as dir separator
    uri = unquote(uri)
    return normpath(uri)


def path_to_uri(path):
    path = normpath(path)
    path = path.replace(sep, '/')
    return quote(path)


def long_path(path):
    """
    Make a path that Windows can open even when it reaches MAX_PATH.

    Blender is not long path aware, so Windows refuses paths of 260 characters
    or more (248 for directories) unless they are absolute and start with \\\\?\\.
    """
    if sys.platform != 'win32':
        return path
    full_path = abspath(path)
    # abspath drops a trailing separator, which Windows still counts
    if len(full_path) < 247 or full_path.startswith(('\\\\?\\', '\\\\.\\')):
        return path
    if full_path.startswith('\\\\'):
        return '\\\\?\\UNC\\' + full_path[2:]
    return '\\\\?\\' + full_path
